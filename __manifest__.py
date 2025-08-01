# -*- coding: utf-8 -*-
{
    # --- Modülün Temel Bilgileri ---
    'name': "Sale Order Line Hotkey (Client Action)",
    'version': '18.0.1.0.0',
    'summary': """
        Adds a button with a hotkey to the Sales Order to add new lines.
    """,
    'description': """
        This module enhances the Sales Order form by adding a button
        to the header which allows users to add a new product line
        using a keyboard shortcut (Alt+A).

        This is achieved by using a Server Action that triggers a custom
        Client Action (JavaScript), which programmatically clicks the
        'Add a product' control in the order lines.
    """,
    'author': "Sizin Adınız",
    'website': "https://www.sizinwebsiteniz.com",
    'category': 'Sales/Sales',

    # --- Bağımlılıklar ---
    # Bu modül, Satış Siparişi modelini ve görünümünü değiştirdiği için 'sale_management' modülüne bağlıdır.
    'depends': [
        'sale_management',
    ],

    # --- Veri Dosyaları ---
    # Odoo'ya hangi XML dosyalarını yükleyeceğini ve hangi sırayla yükleyeceğini söyler.
    # Genellikle önce action'lar, sonra view'lar yüklenir.
    'data': [
        'actions/sale_order_actions.xml',
        'views/sale_order_views.xml',
    ],

    # --- Varlık (Asset) Dosyaları ---
    # JavaScript ve CSS dosyalarının yükleneceği yer.
    # Backend arayüzüne kendi JS dosyamızı ekliyoruz.
    'assets': {
        'web.assets_backend': [
            'sale_order_line_shortcut/static/src/js/sale_order_client_actions.js',
        ],
    },

    # --- Kurulum Bilgileri ---
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',  # Genellikle Odoo modülleri için standart lisans
}