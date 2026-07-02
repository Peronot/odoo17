from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    ai_support_provider = fields.Selection([
        ('ollama', 'Ollama'),
        ('openai_compatible', 'OpenAI Compatible'),
    ], string='AI Support Provider', default='ollama', config_parameter='ai_support.provider')
    ai_support_endpoint_url = fields.Char(
        string='AI Endpoint URL',
        config_parameter='ai_support.endpoint_url',
        help='Example Ollama URL: http://127.0.0.1:11434/api/generate',
    )
    ai_support_model_name = fields.Char(
        string='AI Model Name',
        default='qwen2.5:32b',
        config_parameter='ai_support.model_name',
    )
    ai_support_api_key = fields.Char(
        string='AI API Key',
        config_parameter='ai_support.api_key',
    )
