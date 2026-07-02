# -*- coding: utf-8 -*-
# from odoo import http


# class Jamhuriyo(http.Controller):
#     @http.route('/jamhuriyo/jamhuriyo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/jamhuriyo/jamhuriyo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('jamhuriyo.listing', {
#             'root': '/jamhuriyo/jamhuriyo',
#             'objects': http.request.env['jamhuriyo.jamhuriyo'].search([]),
#         })

#     @http.route('/jamhuriyo/jamhuriyo/objects/<model("jamhuriyo.jamhuriyo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('jamhuriyo.object', {
#             'object': obj
#         })

