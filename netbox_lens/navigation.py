from django.utils.translation import gettext_lazy as _
from netbox.plugins import PluginMenu, PluginMenuItem

menu = PluginMenu(
    label=_("Netdisco"),
    icon_class="mdi mdi-network",
    groups=(
        (
            _("Lookup"),
            (
                PluginMenuItem(
                    link="plugins:netbox_lens:search",
                    link_text=_("Endpoint"),
                    permissions=["netbox_lens.use_lens"],
                ),
            ),
        ),
        (
            _("Reports"),
            (
                PluginMenuItem(
                    link="plugins:netbox_lens:interface_search",
                    link_text=_("Port status"),
                    permissions=["netbox_lens.use_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:mac_history",
                    link_text=_("MAC History"),
                    permissions=["netbox_lens.use_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:arp_history",
                    link_text=_("ARP History"),
                    permissions=["netbox_lens.use_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:down_ports",
                    link_text="Down Ports",
                    permissions=["netbox_lens.use_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:nac_status",
                    link_text="NAC Status",
                    permissions=["netbox_lens.use_lens"],
                ),
            ),
        ),
        (
            _("Issues"),
            tuple(
                PluginMenuItem(
                    link=f"plugins:netbox_lens:issues_{name}",
                    link_text=text,
                    permissions=["netbox_lens.trigger_lens"],
                )
                for name, text in (
                    ("ip_aliases", _("IP Aliases")),
                    ("not_in_netdisco", _("Not in Netdisco")),
                    ("not_in_netbox", _("Not in NetBox")),
                    ("tag_mismatches", _("Tag Mismatches")),
                    ("orphans_braked", _("Orphan Cleanup Braked")),
                )
            ),
        ),
        (
            _("Bulk"),
            (
                PluginMenuItem(
                    link="plugins:netbox_lens:refresh_ips",
                    link_text=_("Refresh IPs"),
                    permissions=["netbox_lens.trigger_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:bulk_sync",
                    link_text=_("Netdisco Sync"),
                    permissions=["netbox_lens.trigger_lens"],
                ),
                PluginMenuItem(
                    link="plugins:netbox_lens:bulk_rebuild",
                    link_text=_("Rebuild Inventory"),
                    permissions=["netbox_lens.trigger_lens"],
                ),
            ),
        ),
        (
            _("Status"),
            (
                PluginMenuItem(
                    link="plugins:netbox_lens:status",
                    link_text=_("Backend"),
                    permissions=["netbox_lens.use_lens"],
                ),
            ),
        ),
    ),
)
