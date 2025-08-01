# -*- coding: utf-8 -*-
# from odoo import http


# class SaleOrderLineShortcut(http.Controller):
#     @http.route('/sale_order_line_shortcut/sale_order_line_shortcut', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/sale_order_line_shortcut/sale_order_line_shortcut/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('sale_order_line_shortcut.listing', {
#             'root': '/sale_order_line_shortcut/sale_order_line_shortcut',
#             'objects': http.request.env['sale_order_line_shortcut.sale_order_line_shortcut'].search([]),
#         })

#     @http.route('/sale_order_line_shortcut/sale_order_line_shortcut/objects/<model("sale_order_line_shortcut.sale_order_line_shortcut"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('sale_order_line_shortcut.object', {
#             'object': obj
#         })

