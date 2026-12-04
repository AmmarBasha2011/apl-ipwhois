"""مولّد تلقائياً — مكتبة ipwhois لـ APL.

مكتبة ipwhois للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipwhois، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPWHOIS_FUNCS = {
    "يبوهويس_اسن_ASN_وريجين": "ipwhois.asn.ASNOrigin",
    "يبوهويس_اسن_ASN_وريجين_بارس_فيلدس": "ipwhois.asn.ASNOrigin.parse_fields",
    "يبوهويس_اسن_ASN_وريجين_جلب_نيتس_رادب": "ipwhois.asn.ASNOrigin.get_nets_radb",
    "يبوهويس_اسن_ASN_وريجين_لوكوب": "ipwhois.asn.ASNOrigin.lookup",
    "يبوهويس_اسن_IPASN": "ipwhois.asn.IPASN",
    "يبوهويس_اسن_IPASN_بارس_فيلدس_دنس": "ipwhois.asn.IPASN.parse_fields_dns",
    "يبوهويس_اسن_IPASN_بارس_فيلدس_فيربوس_دنس": "ipwhois.asn.IPASN.parse_fields_verbose_dns",
    "يبوهويس_اسن_IPASN_بارس_فيلدس_هتب": "ipwhois.asn.IPASN.parse_fields_http",
    "يبوهويس_اسن_IPASN_بارس_فيلدس_وهويس": "ipwhois.asn.IPASN.parse_fields_whois",
    "يبوهويس_اسن_IPASN_لوكوب": "ipwhois.asn.IPASN.lookup",
    "يبوهويس_رداب_RDAP": "ipwhois.rdap.RDAP",
    "يبوهويس_رداب_RDAP_لوكوب": "ipwhois.rdap.RDAP.lookup",
    "يبوهويس_نيت_نيت": "ipwhois.net.Net",
    "يبوهويس_نيت_نيت_جلب_اسن_دنس": "ipwhois.net.Net.get_asn_dns",
    "يبوهويس_نيت_نيت_جلب_اسن_فيربوس_دنس": "ipwhois.net.Net.get_asn_verbose_dns",
    "يبوهويس_نيت_نيت_جلب_اسن_هتب": "ipwhois.net.Net.get_asn_http",
    "يبوهويس_نيت_نيت_جلب_اسن_وريجين_وهويس": "ipwhois.net.Net.get_asn_origin_whois",
    "يبوهويس_نيت_نيت_جلب_اسن_وهويس": "ipwhois.net.Net.get_asn_whois",
    "يبوهويس_نيت_نيت_جلب_هتب_جسون": "ipwhois.net.Net.get_http_json",
    "يبوهويس_نيت_نيت_جلب_هتب_راو": "ipwhois.net.Net.get_http_raw",
    "يبوهويس_نيت_نيت_جلب_هوست": "ipwhois.net.Net.get_host",
    "يبوهويس_نيت_نيت_جلب_وهويس": "ipwhois.net.Net.get_whois",
    "يبوهويس_نير_NIR_وهويس": "ipwhois.nir.NIRWhois",
    "يبوهويس_نير_NIR_وهويس_بارس_فيلدس": "ipwhois.nir.NIRWhois.parse_fields",
    "يبوهويس_نير_NIR_وهويس_جلب_كونتاكت": "ipwhois.nir.NIRWhois.get_contact",
    "يبوهويس_نير_NIR_وهويس_جلب_نيتس_جبنيك": "ipwhois.nir.NIRWhois.get_nets_jpnic",
    "يبوهويس_نير_NIR_وهويس_جلب_نيتس_كرنيك": "ipwhois.nir.NIRWhois.get_nets_krnic",
    "يبوهويس_نير_NIR_وهويس_لوكوب": "ipwhois.nir.NIRWhois.lookup",
    "يبوهويس_وتيلس_جلب_كاونتريس": "ipwhois.utils.get_countries",
    "يبوهويس_وتيلس_فريد_ادريسيس": "ipwhois.utils.unique_addresses",
    "يبوهويس_وتيلس_فريد_يفيرسين": "ipwhois.utils.unique_everseen",
    "يبوهويس_وتيلس_كالكولات_سيدر": "ipwhois.utils.calculate_cidr",
    "يبوهويس_وتيلس_يبف_4_جينيرات_عشوائي": "ipwhois.utils.ipv4_generate_random",
    "يبوهويس_وتيلس_يبف_4_لستريب_زيروس": "ipwhois.utils.ipv4_lstrip_zeros",
    "يبوهويس_وتيلس_يبف_4_هل_ديفينيد": "ipwhois.utils.ipv4_is_defined",
    "يبوهويس_وتيلس_يبف_6_جينيرات_عشوائي": "ipwhois.utils.ipv6_generate_random",
    "يبوهويس_وتيلس_يبف_6_هل_ديفينيد": "ipwhois.utils.ipv6_is_defined",
    "يبوهويس_وهويس_وهويس": "ipwhois.whois.Whois",
    "يبوهويس_وهويس_وهويس_بارس_فيلدس": "ipwhois.whois.Whois.parse_fields",
    "يبوهويس_وهويس_وهويس_جلب_نيتس_ارين": "ipwhois.whois.Whois.get_nets_arin",
    "يبوهويس_وهويس_وهويس_جلب_نيتس_لاكنيك": "ipwhois.whois.Whois.get_nets_lacnic",
    "يبوهويس_وهويس_وهويس_جلب_نيتس_وثير": "ipwhois.whois.Whois.get_nets_other",
    "يبوهويس_وهويس_وهويس_لوكوب": "ipwhois.whois.Whois.lookup",
    "يبوهويس_يبوهويس_IP_وهويس": "ipwhois.ipwhois.IPWhois",
    "يبوهويس_يبوهويس_IP_وهويس_لوكوب_رداب": "ipwhois.ipwhois.IPWhois.lookup_rdap",
    "يبوهويس_يبوهويس_IP_وهويس_لوكوب_وهويس": "ipwhois.ipwhois.IPWhois.lookup_whois",
    "يبوهويس_يكسبيريمينتال_بولك_لوكوب_رداب": "ipwhois.experimental.bulk_lookup_rdap",
    "يبوهويس_يكسبيريمينتال_جلب_بولك_اسن_وهويس": "ipwhois.experimental.get_bulk_asn_whois",
    "يبوهويس_يكسيبتيونس_ASN_بارس_خطأ": "ipwhois.exceptions.ASNParseError",
    "يبوهويس_يكسيبتيونس_ASN_ريجيستري_خطأ": "ipwhois.exceptions.ASNRegistryError",
    "يبوهويس_يكسيبتيونس_ASN_لوكوب_خطأ": "ipwhois.exceptions.ASNLookupError",
    "يبوهويس_يكسيبتيونس_ASN_وريجين_لوكوب_خطأ": "ipwhois.exceptions.ASNOriginLookupError",
    "يبوهويس_يكسيبتيونس_HTTP_لوكوب_خطأ": "ipwhois.exceptions.HTTPLookupError",
    "يبوهويس_يكسيبتيونس_HTTP_معدل_حد_خطأ": "ipwhois.exceptions.HTTPRateLimitError",
    "يبوهويس_يكسيبتيونس_IP_ديفينيد_خطأ": "ipwhois.exceptions.IPDefinedError",
    "يبوهويس_يكسيبتيونس_أساس_يبوهويس_استثناء": "ipwhois.exceptions.BaseIpwhoisException",
    "يبوهويس_يكسيبتيونس_بلاكليست_خطأ": "ipwhois.exceptions.BlacklistError",
    "يبوهويس_يكسيبتيونس_نيت_خطأ": "ipwhois.exceptions.NetError",
    "يبوهويس_يكسيبتيونس_هوست_لوكوب_خطأ": "ipwhois.exceptions.HostLookupError",
    "يبوهويس_يكسيبتيونس_وهويس_لوكوب_خطأ": "ipwhois.exceptions.WhoisLookupError",
    "يبوهويس_يكسيبتيونس_وهويس_معدل_حد_خطأ": "ipwhois.exceptions.WhoisRateLimitError",
    "يبوهويس_يكسيبتيونس_ينفاليد_نيتورك_وبجيكت": "ipwhois.exceptions.InvalidNetworkObject",
    "يبوهويس_يكسيبتيونس_ينفاليد_ينتيتي_كونتاكت_وبجيكت": "ipwhois.exceptions.InvalidEntityContactObject",
    "يبوهويس_يكسيبتيونس_ينفاليد_ينتيتي_وبجيكت": "ipwhois.exceptions.InvalidEntityObject",
}

IPWHOIS_CONSTS = {
    "يبوهويس_رداب_بوتستراب_URL": "ipwhois.rdap.BOOTSTRAP_URL",
    "يبوهويس_نيت_ARIN": "ipwhois.net.ARIN",
    "يبوهويس_نيت_CYMRU_WHOIS": "ipwhois.net.CYMRU_WHOIS",
    "يبوهويس_نيت_IPV4_DNS_ZONE": "ipwhois.net.IPV4_DNS_ZONE",
    "يبوهويس_نيت_IPV6_DNS_ZONE": "ipwhois.net.IPV6_DNS_ZONE",
    "يبوهويس_وتيلس_IP_REGEX": "ipwhois.utils.IP_REGEX",
    "يبوهويس_يكسبيريمينتال_CYMRU_WHOIS": "ipwhois.experimental.CYMRU_WHOIS",
}

IMPORT_MODULES = ['ipwhois', 'ipwhois.asn', 'ipwhois.exceptions', 'ipwhois.experimental', 'ipwhois.ipwhois', 'ipwhois.net', 'ipwhois.nir', 'ipwhois.rdap', 'ipwhois.utils', 'ipwhois.whois']
IMPORT_CHECK = r"(?<![\w.])(?:ipwhois)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPWHOIS_HELP = [
    "# ipwhois - مكتبة ipwhois للغة APL",
]

_IPWHOIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipwhois_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPWHOIS_CONSTS:
        return IPWHOIS_CONSTS[word]
    if word in IPWHOIS_FUNCS:
        return IPWHOIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPWHOIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPWHOIS_TOKEN.sub(_ipwhois_replace, text)
