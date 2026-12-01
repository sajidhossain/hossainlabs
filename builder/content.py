"""Home page content and site settings for Hossain Labs."""

import os
SITE_URL = os.environ.get("SITE_URL", "https://hossainlabs.pages.dev")
SITE_NAME = "Hossain Labs"
PERSON = "Md Sajid Hossain"
TITLE = "Modern Workplace & Data Security Engineer"

# Google Search Console HTML-tag verification code (content of the meta tag)
GOOGLE_SITE_VERIFICATION = ""
TAGLINE = ("Practical guides and real-world fixes for Microsoft Purview, Copilot readiness, Entra ID, "
           "Exchange Online and Hybrid, Intune, and PowerShell automation.")

CONTACT = {
    "email": "sajidhossain171007@outlook.com",
    "whatsapp": "https://wa.me/8801705353581",
    "linkedin": "https://www.linkedin.com/in/sajid-hossain/",
    "upwork": "https://www.upwork.com/freelancers/~01c3644f461703dbb0",
}

TOPICS = {
    "Copilot & AI": ("copilot-ai", "Copilot and AI", "Using Microsoft 365 Copilot and other AI tools without exposing data you did not mean to share."),
    "Microsoft Purview": ("microsoft-purview", "Microsoft Purview", "Sensitivity labels, DLP, insider risk and the Purview controls that protect data across Microsoft 365."),
    "Security & Compliance": ("security-compliance", "Security and compliance", "Authentication, email security and compliance settings explained with real admin cases."),
    "Entra ID & Intune": ("entra-id-intune", "Entra ID and Intune", "Identity, hybrid sync, device management and Microsoft 365 Apps, from day-to-day admin work."),
    "Exchange Online": ("exchange-online", "Exchange Online", "Mail flow, mailboxes, calendars and Exchange Hybrid fixes, with the PowerShell behind them."),
    "Outlook": ("outlook", "Outlook", "Outlook client problems and the settings, profiles and tools that fix them."),
    "PowerShell": ("powershell", "PowerShell", "PowerShell for Microsoft 365 admins, from first commands to working reports."),
    "Microsoft Graph": ("microsoft-graph", "Microsoft Graph", "Microsoft Graph PowerShell for users, licences and directory automation."),
}

# Featured on the home page: (post slug, small label, short card title)
FEATURED = [
    ("bulk-hard-match-entra-id-users-after-ad-rebuild", "Hybrid identity", "Matching Entra ID users after an AD rebuild"),
    ("spf-forwarding-and-srs", "Email security", "Why forwarding changes the SPF result"),
    ("primary-and-archive-mailbox-statistics", "Exchange reporting", "Checking primary and archive mailbox sizes"),
]

STATS = [("9+", "years in IT"), ("10", "Microsoft certifications"), ("3,500+", "mailboxes migrated"), ("80+", "enterprise cases a month")]

WORK = [
    ("Microsoft Purview", "Protecting sensitive data before it reaches AI",
     "In a briefing with Microsoft and Alfa Connections, I showed how sensitive information can leave an organization through Teams or an endpoint. We followed those scenarios through Purview DLP, Insider Risk Management, and Adaptive Protection."),
    ("Microsoft 365 Copilot readiness", "Who can see what before Copilot goes live?",
     "I help teams review Microsoft 365 permissions and sharing settings, identify where sensitive data could be overshared, and plan Purview controls before rolling out Copilot."),
    ("Exchange Online and Hybrid", "Moving 3,500+ mailboxes to Exchange Online",
     "I helped move 3,500+ mailboxes from Google Workspace and IMAP to Exchange Online. In a separate case, I traced an Exchange Hybrid calendar sharing failure to a missing application permission on the dedicated Exchange Hybrid app in Entra ID, and documented the fix."),
]

EXPERTISE = [
    ("Data protection and compliance", "Microsoft Purview", [
        ("Information protection", "Sensitivity labels and data loss prevention policies, including Teams and endpoint scenarios."),
        ("Insider risk", "Insider Risk Management, Adaptive Protection, and Communication Compliance."),
        ("Governance and investigation", "Retention, records management, Microsoft Purview Audit, and eDiscovery."),
    ], "Facilitated a Microsoft and Alfa Connections briefing on data exposure and insider risk scenarios."),
    ("Identity and access", "Microsoft Entra ID", [
        ("Hybrid identity", "Entra Connect, federation, single sign-on, and self-service password reset."),
        ("Access controls", "Conditional Access, MFA, role-based access control, and Privileged Identity Management."),
        ("External and application access", "B2B collaboration, cross-tenant access, multitenant identity, enterprise applications, and app registrations."),
    ], None),
    ("AI readiness and enablement", "Microsoft 365 Copilot and Copilot Studio", [
        ("Data readiness", "Review access and sharing settings and prepare Microsoft 365 data for Copilot adoption."),
        ("Security and governance", "Use Purview controls to protect sensitive information as part of Copilot rollout planning."),
        ("Customer enablement", "Run Copilot and Copilot Studio workshops and demonstrations."),
    ], None),
    ("Threat protection and investigation", "Defender for Office 365 and Sentinel", [
        ("Email protection", "Exchange Online Protection, anti-phishing, spam and malware policies, Safe Links, and Safe Attachments."),
        ("Email investigations", "Threat Explorer and automated investigation and response."),
        ("Security operations", "Microsoft Sentinel alert triage and Kusto Query Language (KQL) for scoping incidents and investigating root causes."),
    ], None),
    ("Messaging and migrations", "Exchange Online and Hybrid", [
        ("Hybrid configuration", "Hybrid Configuration Wizard, Autodiscover, cross-premises Free/Busy, global address lists, and offline address books."),
        ("Mail flow and delivery", "SMTP, connectors, transport rules, message trace, header analysis, and SPF, DKIM, and DMARC."),
        ("Mailbox migrations", "Hybrid and cross-tenant moves, plus Google Workspace and IMAP migrations."),
    ], "Helped move 3,500+ mailboxes from Google Workspace and IMAP to Exchange Online."),
    ("Endpoint management", "Microsoft Intune", [
        ("Provisioning", "Device enrollment and Windows Autopilot."),
        ("Configuration and compliance", "Configuration profiles, device compliance policies, and endpoint security settings."),
        ("Applications and support", "App management and deployment, policy troubleshooting, and escalated Intune support."),
    ], None),
    ("Collaboration and content", "Teams, SharePoint, and OneDrive", [
        ("Teams administration", "Teams policies, troubleshooting, Teams Phone, and Direct Routing."),
        ("SharePoint and OneDrive", "Permissions, external sharing, and content migration with the SharePoint Migration Tool and PnP PowerShell."),
        ("Recovery", "Microsoft 365 Backup."),
    ], "Rolled out Teams, SharePoint, and OneDrive while at Maxwell Group."),
    ("Scripting, servers, and networking", "Automation and infrastructure", [
        ("Automation", "PowerShell, Exchange Online PowerShell, and Microsoft Graph for user and mailbox administration, reporting, and diagnostic log collection."),
        ("Servers and virtualization", "Windows Server, Active Directory, Group Policy, DNS, DHCP, Azure VMs, Hyper-V, and VMware vSphere and ESXi."),
        ("Networking", "Cisco routing and switching, VLANs, OSPF, TCP/IP, and virtual networking."),
    ], "Built PowerShell scripts to speed up log collection for Microsoft enterprise support cases."),
]

REVIEWS = [
    "Excellent work, consistently delivering quality work.",
    "Appreciate your commitment and support to the team.",
    "Grateful for your contributions and support to the team.",
]

FIVERR = "https://www.fiverr.com/s_hossain_bd/"
SERVICES = [
    ("Microsoft Purview", "Protect sensitive information across Microsoft 365 and prepare your data for Copilot.", [
        ("Classification and protection", "Identify sensitive data using sensitive information types and design sensitivity labels for the files, email, and sites in scope."),
        ("Data Loss Prevention", "Design and pilot DLP policies for Exchange Online, SharePoint, OneDrive, Teams, and endpoints as licensed. Review pilot matches before enforcement."),
        ("Insider risk and compliance", "Plan Insider Risk Management and Adaptive Protection. Review retention, records management, Audit, and eDiscovery requirements."),
        ("Copilot data security readiness", "Assess oversharing across SharePoint and OneDrive, review site permissions and external sharing, and prioritize access fixes and Purview controls before rollout."),
    ], [("Purview policy pilots on Fiverr", FIVERR + "configure-microsoft-purview-dlp-and-sensitivity-labels"), ("Discuss Copilot readiness", "#contact")]),
    ("Identity and access with Microsoft Entra ID", "Secure sign-ins, manage privileged roles, and control workforce and guest access.", [
        ("Sign-in security", "Review MFA and design Conditional Access policies by user, app, device, and sign-in context. Validate in report-only mode and pilot changes before enforcing them."),
        ("Privileged access", "Review role assignments and least-privilege access. Plan just-in-time role activation with Privileged Identity Management where licensed."),
        ("Hybrid identity and applications", "Troubleshoot Entra Connect and federation, configure SSO for enterprise apps, and review app registrations, B2B guests, and cross-tenant access."),
    ], [("Entra ID access reviews on Fiverr", FIVERR + "configure-microsoft-entra-id-mfa-and-conditional-access")]),
    ("Email communication and security", "Plan, troubleshoot, and secure email across Exchange Online and Exchange Hybrid.", [
        ("Exchange Hybrid and migration", "Review Hybrid Configuration Wizard settings, connectors, Autodiscover, and cross-premises Free/Busy. Plan mailbox moves from on-premises Exchange, Google Workspace, IMAP, or another Microsoft 365 tenant."),
        ("Mail flow and deliverability", "Use message trace, headers, and non-delivery reports to investigate failures. Review SMTP relay, connectors, transport rules, and MX, SPF, DKIM, and DMARC records."),
        ("Defender for Office 365", "Review anti-phishing, spam, and malware policies. Configure Safe Links and Safe Attachments and investigate suspicious messages in Threat Explorer."),
    ], [("Exchange troubleshooting on Fiverr", FIVERR + "troubleshoot-microsoft-365-and-exchange-online-issues")]),
    ("Microsoft 365 administration", "Get help operating your tenant, resolving escalated issues, and rolling out new services.", [
        ("Tenant operations and licensing", "Manage users, groups, licenses, and service settings. Check service health and document findings and agreed configuration changes."),
        ("Teams, SharePoint, and OneDrive", "Troubleshoot Teams policies and collaboration issues. Review SharePoint permissions and external sharing, resolve OneDrive sync issues, and plan SharePoint and OneDrive migrations."),
        ("Exchange Online and endpoints", "Manage shared mailboxes and delegation, troubleshoot Outlook, and support Intune enrollment, compliance, and Windows Autopilot."),
        ("Microsoft 365 Copilot rollout", "Review licensing and pilot groups, plan the rollout, and deliver Microsoft 365 Copilot and Copilot Studio workshops."),
    ], [("Microsoft 365 support on Fiverr", FIVERR + "provide-microsoft-365-admin-and-technical-support")]),
]

EXPERIENCE = [
    ("Alfa Connections", "Microsoft 365 Specialist", "May 2026 – Present",
     "I deliver tenant security reviews, investigate alerts with Sentinel and KQL, and run Copilot and Copilot Studio workshops. One engagement combined an environment review with three months of L2 support."),
    ("Technodera", "Microsoft Solution Architect", "July 2025 – Present",
     "I translate business requirements into Azure and Microsoft 365 designs and work with developers, administrators, and security teams on implementation and documentation."),
    ("Microsoft", "Microsoft 365 Support Engineer (contract via Upwork)", "May 2025 – November 2026",
     "I supported Microsoft customers and partners with escalated Exchange Online, hybrid Exchange, Entra ID, Purview, and Defender for Office 365 issues."),
    ("Shanghai Wicresoft", "Microsoft 365 Technical Support Engineer", "July 2023 – April 2025",
     "I handled 80+ enterprise support cases per month for Microsoft Premier and Unified customers and wrote PowerShell scripts to speed up log collection."),
    ("Maxwell Group", "Senior System Administrator", "March 2020 – June 2023",
     "I managed Active Directory and Windows Server across sites, rolled out Teams, SharePoint, and OneDrive, and contributed to the 3,500+ mailbox migration."),
    ("Contessa Solutions and Consultants", "Technical Engineer", "December 2017 – March 2020",
     "I supported users and maintained Active Directory, routers, switches, firewalls, and security updates."),
]

CERTS = [
    ("Microsoft 365 administration", [("MS-102", "Administrator Expert"), ("MD-102", "Endpoint Administrator Associate")]),
    ("Identity, data security, and security operations", [("SC-300", "Identity and Access Administrator Associate"), ("SC-401", "Information Security Administrator Associate"), ("SC-200", "Security Operations Analyst Associate"), ("SC-500", "Cloud and AI Security Engineer Associate")]),
    ("AI and business solutions", [("AB-100", "Agentic AI Business Solutions Architect Expert"), ("AI-103", "Azure AI Apps and Agents Developer Associate")]),
    ("Fundamentals", [("AZ-900", "Azure Fundamentals"), ("SC-900", "Security, Compliance, and Identity Fundamentals")]),
]

NETWORKING = [
    ("HCIA Datacom", "Huawei Technologies Co., Ltd. Valid through 21 Oct 2023."),
    ("CCNA Routing and Switching (course completion)", "Cisco Networking Academy at AIUB, American International University-Bangladesh. Introduction to Networks (completed 20 Sep 2017), Routing and Switching Essentials (certificate dated 30 Jan 2018), Connecting Networks (completed 13 Jul 2018)."),
]

ABOUT = ("I'm Md Sajid Hossain, a Modern Workplace and Data Security Engineer based in Dhaka. For more than nine years I have run, fixed, "
         "and secured Microsoft environments: first Active Directory, servers, and networks, then Exchange, Entra ID, Intune, and Microsoft Purview. "
         "On this site I share what I learn from real tenants and real support cases, with the steps and PowerShell that actually worked.")
