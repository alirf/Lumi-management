import frappe


def execute():
	"""Set Persian as the site's global default language."""
	frappe.translate.set_default_language("fa")
	frappe.db.set_single_value("System Settings", "language", "fa")
