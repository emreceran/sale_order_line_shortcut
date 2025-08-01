/** @odoo-module */

import { registry } from "@web/core/registry";

function clickAddProductLine(env, action) {
    // SİZİN TARİF ETTİĞİNİZ KESİN SEÇİCİ:
    // o_field_x2many_list_row_add sınıfına sahip td'nin içindeki <a> elementi.
    const selector = 'td.o_field_x2many_list_row_add a';

    const addButton = document.querySelector(selector);

    if (addButton) {
        // Buton bulunduysa, tıkla.
        addButton.click();
    } else {
        // Eğer bu seçici bile çalışmazsa, durum gerçekten beklenmediktir.
        env.services.notification.add(
            `Satır Ekle hücresi (${selector}) bulunamadı.`,
            { type: "danger" }
        );
    }
}

// Client Action'ı kaydediyoruz.
registry.category("actions").add("sale_order_line_shortcut.click_add_product_line", clickAddProductLine);