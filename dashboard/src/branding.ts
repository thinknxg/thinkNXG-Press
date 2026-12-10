// thinkNXG Press branding and repository defaults used across the dashboard.
// Server-side equivalents live in press/branding.py and Press Settings > Branding.

export const PRODUCT_NAME = 'thinkNXG Press';
export const CLOUD_NAME = 'thinkNXG Cloud';
export const FRAMEWORK_NAME = 'thinkNXG';
export const FRAMEWORK_TITLE = 'thinkNXG Framework';
export const ERP_NAME = 'thinkNXG ERP';

export const WEBSITE_URL = 'https://thinknxg.com';
export const CLOUD_URL = 'https://thinknxgcloud.com';
export const DOCS_URL = 'https://docs.thinknxg.com/thinknxgcloud';
export const SUPPORT_URL = 'https://thinknxg.com/thinkdesk';
export const RELEASES_URL = 'https://github.com/thinknxg/thinkNXG-Press/releases';

export const GITHUB_ORGANIZATION = 'thinknxg';
export const FRAMEWORK_REPOSITORY_URL = 'https://github.com/thinknxg/thinkNXG';
export const FRAMEWORK_BRANCH = 'version-16';

// Owners whose apps are treated as first-party; mirrors TRUSTED_REPOSITORY_OWNERS in press/branding.py
export const TRUSTED_REPOSITORY_OWNERS = [GITHUB_ORGANIZATION, 'frappe'];

export function isTrustedRepositoryOwner(owner?: string | null): boolean {
	return TRUSTED_REPOSITORY_OWNERS.includes((owner || '').toLowerCase());
}

export function docsUrl(path: string = ''): string {
	return path ? `${DOCS_URL}/${path.replace(/^\/+/, '')}` : DOCS_URL;
}
