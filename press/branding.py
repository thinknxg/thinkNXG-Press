# Copyright (c) 2026, thinkNXG and contributors
# For license information, please see license.txt
"""thinkNXG Press branding and default repository sources.

Module constants are the defaults. Press Settings > Branding overrides them at
runtime through `get_branding()`; import-time constants (docs links) use the
defaults directly.
"""

from __future__ import annotations

import frappe

PRODUCT_NAME = "thinkNXG Press"
CLOUD_NAME = "thinkNXG Cloud"

# `Server` header values that thinkNXG Agent's nginx proxies send. A domain whose
# response carries one of these points straight at us (not through a CDN).
# "Frappe Cloud" stays for proxies still running an older Agent.
PROXY_SERVER_HEADERS = (CLOUD_NAME, "Frappe Cloud")
FRAMEWORK_NAME = "thinkNXG"
FRAMEWORK_TITLE = "thinkNXG Framework"
ERP_NAME = "thinkNXG ERP"

WEBSITE_URL = "https://thinknxg.com"
CLOUD_URL = "https://thinknxgcloud.com"
DOCS_BASE_URL = "https://docs.thinknxg.com/thinknxgcloud"
FRAMEWORK_DOCS_URL = "https://docs.thinknxg.com/thinknxgframework"
ERP_DOCS_URL = "https://docs.thinknxg.com/thinknxgerp"
SUPPORT_URL = "https://thinknxg.com/thinkdesk"
FORUM_URL = "https://discuss.thinknxg.com"
RELEASES_URL = "https://github.com/thinknxg/thinkNXG-Press/releases"

GITHUB_ORGANIZATION = "thinknxg"
FRAMEWORK_REPOSITORY_URL = "https://github.com/thinknxg/thinkNXG"
FRAMEWORK_BRANCH = "version-16"

# Owners whose public apps are treated as first-party (compatibility-checked) apps.
# frappe stays trusted so existing benches built from upstream keep working.
TRUSTED_REPOSITORY_OWNERS = (GITHUB_ORGANIZATION, "frappe")

# Verified thinknxg repositories, keyed by the Python app name they ship.
APP_REPOSITORIES = {
	"frappe": ("https://github.com/thinknxg/thinkNXG", "version-16"),
	"erpnext": ("https://github.com/thinknxg/thinkNXG-ERP", "version-16"),
	"hrms": ("https://github.com/thinknxg/thinkNXG-HRMS", "version-16"),
	"crm": ("https://github.com/thinknxg/thinkNXG-CRM", "version-16"),
	"lending": ("https://github.com/thinknxg/thinkNXG-LENDING", "version-16"),
	"payments": ("https://github.com/thinknxg/thinkNXG-PAYMENTS", "version-16"),
	"raven": ("https://github.com/thinknxg/thinkNXG-Raven", "main"),
	"builder": ("https://github.com/thinknxg/thinknxg-builder", "develop"),
	"drive": ("https://github.com/thinknxg/thinkNXG-Drive", "develop"),
	"lms": ("https://github.com/thinknxg/thinkNXG-LMS", "main"),
	"wiki": ("https://github.com/thinknxg/thinkNXG-Wiki", "main"),
	"studio": ("https://github.com/thinknxg/thinkNXG-Studio", "develop"),
	"pilot": ("https://github.com/thinknxg/thinkNXG-Pilot", "main"),
}

# Press Settings field -> default value
SETTINGS_DEFAULTS = {
	"brand_cloud_name": CLOUD_NAME,
	"brand_framework_name": FRAMEWORK_NAME,
	"brand_docs_base_url": DOCS_BASE_URL,
	"brand_support_url": SUPPORT_URL,
	"default_github_organization": GITHUB_ORGANIZATION,
	"framework_repository_url": FRAMEWORK_REPOSITORY_URL,
	"framework_branch": FRAMEWORK_BRANCH,
	"trusted_repository_owners": "\n".join(TRUSTED_REPOSITORY_OWNERS),
}


def get_branding() -> frappe._dict:
	"""Branding values from Press Settings, falling back to the defaults above."""
	values = frappe._dict(SETTINGS_DEFAULTS)
	settings = _get_press_settings()
	for field in SETTINGS_DEFAULTS:
		if value := (settings.get(field) if settings else None):
			values[field] = value
	return values


def _get_press_settings():
	try:
		return frappe.get_cached_doc("Press Settings")
	except Exception:
		# Settings can be unavailable during install and in bare unit tests
		return None


def get_trusted_repository_owners() -> set[str]:
	owners = get_branding().trusted_repository_owners
	owners = {owner.strip().lower() for owner in owners.replace(",", "\n").splitlines() if owner.strip()}
	owners.add(get_branding().default_github_organization.strip().lower())
	return owners


def is_trusted_repository_owner(owner: str | None) -> bool:
	return bool(owner) and owner.lower() in get_trusted_repository_owners()


def get_default_repository_url(app: str, owner: str | None = None) -> str:
	"""Repository for a bare app name in `required_apps`, preferring verified thinknxg forks."""
	if owner:
		return f"https://github.com/{owner}/{app}"
	if app == "frappe":
		return get_branding().framework_repository_url
	if app in APP_REPOSITORIES:
		return APP_REPOSITORIES[app][0]
	# No verified thinknxg fork: keep the upstream location instead of guessing a URL
	return f"https://github.com/frappe/{app}"


def get_framework_source() -> frappe._dict:
	branding = get_branding()
	return frappe._dict(
		repository_url=branding.framework_repository_url,
		branch=branding.framework_branch,
		organization=branding.default_github_organization,
	)


def sort_sources_by_preferred_owner(sources: list) -> list:
	"""Default-organization sources first, then other trusted owners, then the rest."""
	default_owner = get_branding().default_github_organization.lower()
	trusted = get_trusted_repository_owners()

	def rank(source) -> int:
		owner = (source.get("repository_owner") or "").lower()
		return 0 if owner == default_owner else 1 if owner in trusted else 2

	return sorted(sources, key=rank)
