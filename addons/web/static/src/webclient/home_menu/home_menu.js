/** @odoo-module **/

import { computeAppsAndMenuItems } from "@web/webclient/menus/menu_helpers";
import { useService } from "@web/core/utils/hooks";

import { Component } from "@odoo/owl";

export class HomeMenu extends Component {
    setup() {
        this.menuService = useService("menu");
    }

    get apps() {
        const { apps } = computeAppsAndMenuItems(this.menuService.getMenuAsTree("root"));
        return apps.map((app) => ({
            ...app,
            iconSrc: this.getIconSrc(app),
        }));
    }

    getIconSrc(app) {
        if (!app.webIconData) {
            return false;
        }
        if (app.webIconData.startsWith("data:image")) {
            return app.webIconData;
        }
        const mimetype = app.webIconDataMimetype || "";
        const prefix = mimetype
            ? `data:${mimetype};base64,`
            : app.webIconData.startsWith("P")
            ? "data:image/svg+xml;base64,"
            : "data:image/png;base64,";
        return prefix + app.webIconData.replace(/\s/g, "");
    }

    getMenuItemHref(app) {
        const parts = [`menu_id=${app.id}`];
        if (app.actionID) {
            parts.push(`action=${app.actionID}`);
        }
        return "#" + parts.join("&");
    }

    async openApp(app) {
        this.env.bus.trigger("HOME-MENU:CLOSE");
        await this.menuService.selectMenu(app);
    }
}

HomeMenu.template = "web.HomeMenu";
HomeMenu.props = {};
