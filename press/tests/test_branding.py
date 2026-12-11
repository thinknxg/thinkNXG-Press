# Copyright (c) 2026, thinkNXG and contributors
# For license information, please see license.txt

import frappe
from frappe.tests.utils import FrappeTestCase

from press import branding
from press.press.doctype.app_source.app_source import AppSource


class TestBranding(FrappeTestCase):
	def tearDown(self):
		frappe.db.rollback()
		frappe.clear_document_cache("Press Settings", "Press Settings")

	def set_setting(self, field: str, value: str | None):
		frappe.db.set_single_value("Press Settings", field, value)
		frappe.clear_document_cache("Press Settings", "Press Settings")

	def test_framework_source_defaults_to_thinknxg_repository_on_version_16(self):
		self.set_setting("framework_repository_url", None)
		self.set_setting("framework_branch", None)
		source = branding.get_framework_source()
		self.assertEqual(source.repository_url, "https://github.com/thinknxg/thinkNXG")
		self.assertEqual(source.branch, "version-16")
		self.assertEqual(source.organization, "thinknxg")

	def test_framework_source_follows_press_settings_override(self):
		self.set_setting("framework_repository_url", "https://github.com/acme/framework")
		self.set_setting("framework_branch", "main")
		source = branding.get_framework_source()
		self.assertEqual(
			(source.repository_url, source.branch), ("https://github.com/acme/framework", "main")
		)

	def test_thinknxg_and_frappe_owners_are_trusted_but_other_organizations_are_not(self):
		self.set_setting("trusted_repository_owners", None)
		self.assertTrue(branding.is_trusted_repository_owner("thinknxg"))
		self.assertTrue(branding.is_trusted_repository_owner("ThinkNXG"))
		self.assertTrue(branding.is_trusted_repository_owner("frappe"))
		self.assertFalse(branding.is_trusted_repository_owner("acme"))
		self.assertFalse(branding.is_trusted_repository_owner(None))

	def test_default_github_organization_is_always_trusted_even_if_missing_from_the_list(self):
		self.set_setting("trusted_repository_owners", "frappe")
		self.set_setting("default_github_organization", "acme")
		self.assertTrue(branding.is_trusted_repository_owner("acme"))
		self.assertFalse(branding.is_trusted_repository_owner("thinknxg"))

	def test_bare_required_app_resolves_to_verified_thinknxg_fork(self):
		self.assertEqual(
			branding.get_default_repository_url("erpnext"), "https://github.com/thinknxg/thinkNXG-ERP"
		)
		self.assertEqual(
			branding.get_default_repository_url("hrms"), "https://github.com/thinknxg/thinkNXG-HRMS"
		)

	def test_bare_required_app_without_thinknxg_fork_keeps_upstream_url_instead_of_guessing(self):
		self.assertEqual(
			branding.get_default_repository_url("insights"), "https://github.com/frappe/insights"
		)

	def test_explicit_owner_in_required_app_is_kept(self):
		self.assertEqual(
			branding.get_default_repository_url("erpnext", "acme"), "https://github.com/acme/erpnext"
		)

	def test_set_required_apps_resolves_bare_and_owner_qualified_names(self):
		source = AppSource({"doctype": "App Source", "required_apps": []})
		source.set_required_apps("'erpnext', \"acme/custom_app\"")
		self.assertEqual(
			[row.repository_url for row in source.required_apps],
			["https://github.com/thinknxg/thinkNXG-ERP", "https://github.com/acme/custom_app"],
		)

	def test_sources_from_default_organization_sort_before_trusted_and_external_owners(self):
		self.set_setting("trusted_repository_owners", None)
		self.set_setting("default_github_organization", None)
		sources = [
			frappe._dict(repository_owner="acme"),
			frappe._dict(repository_owner="frappe"),
			frappe._dict(repository_owner="thinknxg"),
		]
		ordered = [source.repository_owner for source in branding.sort_sources_by_preferred_owner(sources)]
		self.assertEqual(ordered, ["thinknxg", "frappe", "acme"])


class TestProxyServerHeaders(FrappeTestCase):
	def test_new_and_legacy_agent_headers_are_both_ours(self):
		self.assertIn("thinkNXG Cloud", branding.PROXY_SERVER_HEADERS)
		self.assertIn("Frappe Cloud", branding.PROXY_SERVER_HEADERS)
