from odoo import http
from odoo.http import request


class AiSupportController(http.Controller):

    @http.route('/ai-support', type='http', auth='public', website=True)
    def ai_support_page(self, **kwargs):
        return request.render('ai_support.ai_support_public_page', {
            'session': None,
            'answer': None,
            'error': None,
        })

    @http.route('/ai-support/send', type='http', auth='public', website=True, methods=['POST'], csrf=True)
    def ai_support_send(self, **post):
        try:
            session = request.env['ai.support.session'].sudo().create({
                'name': 'Website AI Support Chat',
                'customer_name': post.get('customer_name'),
                'customer_email': post.get('customer_email'),
                'customer_phone': post.get('customer_phone'),
                'topic': post.get('topic') or 'general',
                'pending_message': post.get('message'),
            })
            answer = session._send_to_ai()
            return request.render('ai_support.ai_support_public_page', {
                'session': session,
                'answer': answer,
                'error': None,
            })
        except Exception as exc:
            return request.render('ai_support.ai_support_public_page', {
                'session': None,
                'answer': None,
                'error': str(exc),
            })
