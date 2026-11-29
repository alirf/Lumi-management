import frappe


def execute():
	"""Set Persian as the site's default language."""
	frappe.db.set_single_value("System Settings", "language", "fa")
