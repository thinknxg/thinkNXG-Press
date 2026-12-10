<div align="center" markdown="1">

<img src="press/public/images/thinknxg-mark.png" alt="thinkNXG Press logo" width="80"/>
<h1>thinkNXG Press</h1>

**Full-service cloud hosting for the thinkNXG stack. Powers thinkNXG Cloud.**

</div>

<div align="center">
	<a href="https://thinknxgcloud.com">thinkNXG Cloud</a>
	-
	<a href="https://docs.thinknxg.com/thinknxgcloud">Documentation</a>
	-
	<a href="https://thinknxg.com/thinkdesk">Support</a>
</div>

## thinkNXG Press

thinkNXG Press is open-source cloud hosting for the thinkNXG stack: thinkNXG Framework, thinkNXG ERP, thinkNXG HR, thinkNXG CRM and any other compatible app. It runs [thinkNXG Cloud](https://thinknxgcloud.com).

thinkNXG Press is based on [Frappe Press](https://github.com/frappe/press) and is distributed under the same license (see [license.txt](license.txt)).

### Key Features

- **Multitenancy Made Easy**: Run many sites on one platform, each with its own app versions, with independent updates and minimal downtime, even for large sites.
- **Dashboard**: One place to manage apps, servers, sites, billing, backups and updates, with real-time insight into every operation.
- **Permissions**: Granular access control lets team owners give each member access to only the resources and actions their role needs.
- **Simplified Management**: Automated backups, real-time monitoring, role-based access and easy scaling for growing thinkNXG environments.
- **Billing**: Daily or monthly subscriptions, flexible payment methods, wallet credits and ERP integration for customer invoicing and payments.
- **Marketplace**: Developers list apps with flexible pricing, compatibility checks, and a streamlined system for sales and payouts. Apps from the [thinkNXG GitHub organization](https://github.com/thinknxg) are the default sources, and apps from any other GitHub organization can be added.

### Repository sources

thinkNXG Press uses the thinkNXG ecosystem by default:

| Setting | Default |
| --- | --- |
| GitHub organization | [`thinknxg`](https://github.com/thinknxg) |
| Framework repository | [`thinknxg/thinkNXG`](https://github.com/thinknxg/thinkNXG/tree/version-16) |
| Framework branch | `version-16` |
| Documentation | [docs.thinknxg.com/thinknxgcloud](https://docs.thinknxg.com/thinknxgcloud) |

Change these in **Press Settings > Branding**. The code defaults live in [`press/branding.py`](press/branding.py) (backend) and [`dashboard/src/branding.ts`](dashboard/src/branding.ts) (dashboard). Custom repositories, other GitHub organizations and private repositories connected through the GitHub App stay fully supported.

### Under the Hood

- [**thinkNXG Framework**](https://github.com/thinknxg/thinkNXG): A full-stack web application framework written in Python and JavaScript, with a database abstraction layer, user authentication and a REST API.
- [**Frappe UI**](https://github.com/frappe/frappe-ui): A Vue-based component library for the dashboard single-page application.
- [**Agent**](https://github.com/frappe/agent): A Flask app that runs on each server, through which Press manages sites and benches.
- [**Docker**](https://www.docker.com): Builds and packages benches into portable containers.
- [**Ansible**](https://www.ansible.com): Provisions and configures servers.

## Setup

To self-host or to set up thinkNXG Press locally, follow the [Local Development Environment Setup Guide](https://docs.thinknxg.com/thinknxgcloud/local-fc-setup).

### Pre-commit

The repository includes a [pre-commit](https://pre-commit.com/) hook. Set it up with the [setup-pre-commit.sh](setup-pre-commit.sh) script.

## Learn and connect

- [Community Forum](https://discuss.thinknxg.com)
- [Documentation](https://docs.thinknxg.com/thinknxgcloud)
- [Support](https://thinknxg.com/thinkdesk)

<br/>
<div align="center" style="padding-top: 0.75rem;">
	<a href="https://thinknxg.com" target="_blank">
		<img src="press/public/images/thinknxg-logo.png" alt="thinkNXG" height="28"/>
	</a>
</div>
