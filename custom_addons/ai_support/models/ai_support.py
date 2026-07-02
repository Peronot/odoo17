import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from odoo import _, api, fields, models
from odoo.exceptions import UserError


class AiSupportSession(models.Model):
    _name = 'ai.support.session'
    _description = 'AI Support Session'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(default='New AI Support Chat', required=True, tracking=True)
    customer_name = fields.Char(string='Customer Name', tracking=True)
    customer_email = fields.Char(string='Customer Email')
    customer_phone = fields.Char(string='Customer Phone')
    topic = fields.Selection([
        ('general', 'General'),
        ('sales', 'Sales'),
        ('invoice', 'Invoice'),
        ('delivery', 'Delivery'),
        ('technical', 'Technical'),
        ('accounting', 'Accounting'),
    ], default='general', tracking=True)
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent'),
    ], default='1', tracking=True)
    active = fields.Boolean(default=True)
    state = fields.Selection([
        ('new', 'New'),
        ('ai', 'AI Handling'),
        ('handoff', 'Human Handoff'),
        ('done', 'Done'),
    ], default='new', tracking=True)
    assigned_user_id = fields.Many2one('res.users', string='Assigned Support User', tracking=True)
    support_message_ids = fields.One2many('ai.support.message', 'session_id', string='Conversation')
    message_count = fields.Integer(compute='_compute_message_count')
    pending_message = fields.Text(string='Customer Message')
    last_ai_response = fields.Text(readonly=True)
    handoff_requested = fields.Boolean(default=False, tracking=True)

    @api.depends('support_message_ids')
    def _compute_message_count(self):
        for session in self:
            session.message_count = len(session.support_message_ids)

    def action_send_to_ai(self):
        for session in self:
            session._send_to_ai()
        return True

    def action_request_handoff(self):
        for session in self:
            session._request_handoff()
            answer = session._handoff_answer()
            session.last_ai_response = answer
            self.env['ai.support.message'].create({
                'session_id': session.id,
                'role': 'assistant',
                'body': answer,
            })
        return True

    def action_mark_done(self):
        self.write({'state': 'done'})
        return True

    def action_reset_to_ai(self):
        self.write({'state': 'ai', 'handoff_requested': False})
        return True

    def _send_to_ai(self):
        self.ensure_one()
        message = (self.pending_message or '').strip()
        if not message:
            answer = _('Write the customer question in Customer Message, then click Send to AI.')
            self.last_ai_response = answer
            self.state = 'ai'
            self.env['ai.support.message'].create({
                'session_id': self.id,
                'role': 'assistant',
                'body': answer,
            })
            return answer

        self.env['ai.support.message'].create({
            'session_id': self.id,
            'role': 'customer',
            'body': message,
        })
        self.pending_message = False

        if self._is_handoff_message(message):
            self._request_handoff()
            answer = self._handoff_answer()
        else:
            answer = self._generate_ai_answer(message)
            self.state = 'ai'

        self.last_ai_response = answer
        self.env['ai.support.message'].create({
            'session_id': self.id,
            'role': 'assistant',
            'body': answer,
        })
        return answer

    def _is_handoff_message(self, message):
        text = message.lower()
        keywords = [
            'human', 'agent', 'admin', 'support', 'customer care',
            'bini aadam', 'bini adam', 'qof', 'shaqaale', 'operator',
            'ila xiriiri', 'laygu xiro', 'igu xir', 'qof ii xir',
        ]
        return any(keyword in text for keyword in keywords)

    def _request_handoff(self):
        self.ensure_one()
        user = self._find_support_user()
        vals = {
            'state': 'handoff',
            'handoff_requested': True,
        }
        if user:
            vals['assigned_user_id'] = user.id
        self.write(vals)
        if user:
            self.message_post(body=_('Human handoff requested. Assigned to %s.') % user.name)
        else:
            self.message_post(body=_('Human handoff requested, but no internal support user was found.'))

    def _find_support_user(self):
        group_user = self.env.ref('base.group_user', raise_if_not_found=False)
        domain = [('active', '=', True), ('share', '=', False)]
        if group_user:
            domain.append(('groups_id', 'in', group_user.id))
        users = self.env['res.users'].search(domain, limit=20)
        if self.env.user in users and not self.env.user._is_public():
            return self.env.user
        return users[:1]

    def _handoff_answer(self):
        self.ensure_one()
        if self.assigned_user_id:
            return _('I will connect you to a human support agent. %s has been assigned to help you.') % self.assigned_user_id.name
        return _('I will connect you to a human support agent. Your request has been marked for customer care.')

    def _generate_ai_answer(self, message):
        self.ensure_one()
        config = self.env['ir.config_parameter'].sudo()
        endpoint = config.get_param('ai_support.endpoint_url')
        model = config.get_param('ai_support.model_name') or 'qwen2.5:32b'
        provider = config.get_param('ai_support.provider') or 'ollama'
        api_key = config.get_param('ai_support.api_key')

        if endpoint:
            try:
                answer = self._call_ai_endpoint(endpoint, model, provider, api_key, message)
                if answer:
                    return answer
            except Exception as exc:
                return _('AI endpoint failed, so fallback mode answered. Error: %s') % exc

        return self._fallback_answer(message)

    def _call_ai_endpoint(self, endpoint, model, provider, api_key, message):
        history = self._build_history(message)
        if provider == 'openai_compatible':
            payload = {
                'model': model,
                'messages': history,
                'temperature': 0.2,
            }
            response = self._post_json(endpoint, payload, api_key=api_key)
            return response['choices'][0]['message']['content'].strip()

        prompt = '\n'.join('%s: %s' % (item['role'], item['content']) for item in history)
        payload = {
            'model': model,
            'prompt': prompt,
            'stream': False,
        }
        response = self._post_json(endpoint, payload, api_key=api_key)
        return (response.get('response') or response.get('message', {}).get('content') or '').strip()

    def _post_json(self, endpoint, payload, api_key=None):
        headers = {'Content-Type': 'application/json'}
        if api_key:
            headers['Authorization'] = 'Bearer %s' % api_key
        request = Request(
            endpoint,
            data=json.dumps(payload).encode('utf-8'),
            headers=headers,
            method='POST',
        )
        try:
            with urlopen(request, timeout=45) as response:
                return json.loads(response.read().decode('utf-8'))
        except HTTPError as exc:
            raise UserError(_('AI HTTP error: %s') % exc.read().decode('utf-8', errors='ignore'))
        except URLError as exc:
            raise UserError(_('AI connection error: %s') % exc)

    def _build_history(self, message):
        system_prompt = (
            'You are an Odoo customer support assistant. Answer clearly and briefly. '
            'If the customer asks for a human, tell them you will connect them to customer care. '
            'Do not invent invoice, sale order, payment, or delivery data if tools are not available.'
        )
        history = [{'role': 'system', 'content': system_prompt}]
        messages = self.support_message_ids.sorted(key=lambda msg: msg.create_date or fields.Datetime.now())[-10:]
        for msg in messages:
            role = 'assistant' if msg.role == 'assistant' else 'user'
            history.append({'role': role, 'content': msg.body or ''})
        history.append({'role': 'user', 'content': message})
        return history

    def _fallback_answer(self, message):
        text = message.lower()
        if 'invoice' in text or 'qaansheeg' in text:
            return _('I can help with invoices. For exact invoice status, customer care must verify your account or connect live Odoo invoice tools.')
        if 'order' in text or 'dalab' in text:
            return _('I can help with order status. For exact order status, connect Odoo sale/order tools or request human support.')
        if 'balance' in text or 'lacag' in text:
            return _('I can help with balance questions. For exact balance, customer care should verify the customer account.')
        return _('I am your AI support assistant. I can answer basic questions, or say "human" to connect with customer care.')


class AiSupportMessage(models.Model):
    _name = 'ai.support.message'
    _description = 'AI Support Message'
    _order = 'create_date asc, id asc'

    session_id = fields.Many2one('ai.support.session', required=True, ondelete='cascade')
    role = fields.Selection([
        ('customer', 'Customer'),
        ('assistant', 'AI Assistant'),
        ('agent', 'Human Agent'),
    ], required=True, default='customer')
    body = fields.Text(required=True)
