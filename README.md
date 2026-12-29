Last updated: 2026-12-04

# مكتبة ipwhois للغة APL

مكتبة ipwhois للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ipwhois`.

## التثبيت

```
عمار مكتبة تحميل ipwhois
```

أو من داخل مشروعك:

```apl
استورد ipwhois
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ipwhois`، فلازم تكون متسطبة:

```
pip install ipwhois
```

## الكلمات اللي بتضيفها

**71 عنصراً عربياً** (الدوال: 64، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبوهويس_اسن_ASN_وريجين` | `ipwhois.asn.ASNOrigin` | دالة |
| `يبوهويس_اسن_ASN_وريجين_بارس_فيلدس` | `ipwhois.asn.ASNOrigin.parse_fields` | دالة |
| `يبوهويس_اسن_ASN_وريجين_جلب_نيتس_رادب` | `ipwhois.asn.ASNOrigin.get_nets_radb` | دالة |
| `يبوهويس_اسن_ASN_وريجين_لوكوب` | `ipwhois.asn.ASNOrigin.lookup` | دالة |
| `يبوهويس_اسن_IPASN` | `ipwhois.asn.IPASN` | دالة |
| `يبوهويس_اسن_IPASN_بارس_فيلدس_دنس` | `ipwhois.asn.IPASN.parse_fields_dns` | دالة |
| `يبوهويس_اسن_IPASN_بارس_فيلدس_فيربوس_دنس` | `ipwhois.asn.IPASN.parse_fields_verbose_dns` | دالة |
| `يبوهويس_اسن_IPASN_بارس_فيلدس_هتب` | `ipwhois.asn.IPASN.parse_fields_http` | دالة |
| `يبوهويس_اسن_IPASN_بارس_فيلدس_وهويس` | `ipwhois.asn.IPASN.parse_fields_whois` | دالة |
| `يبوهويس_اسن_IPASN_لوكوب` | `ipwhois.asn.IPASN.lookup` | دالة |
| `يبوهويس_رداب_RDAP` | `ipwhois.rdap.RDAP` | دالة |
| `يبوهويس_رداب_RDAP_لوكوب` | `ipwhois.rdap.RDAP.lookup` | دالة |
| `يبوهويس_نيت_نيت` | `ipwhois.net.Net` | دالة |
| `يبوهويس_نيت_نيت_جلب_اسن_دنس` | `ipwhois.net.Net.get_asn_dns` | دالة |
| `يبوهويس_نيت_نيت_جلب_اسن_فيربوس_دنس` | `ipwhois.net.Net.get_asn_verbose_dns` | دالة |
| `يبوهويس_نيت_نيت_جلب_اسن_هتب` | `ipwhois.net.Net.get_asn_http` | دالة |
| `يبوهويس_نيت_نيت_جلب_اسن_وريجين_وهويس` | `ipwhois.net.Net.get_asn_origin_whois` | دالة |
| `يبوهويس_نيت_نيت_جلب_اسن_وهويس` | `ipwhois.net.Net.get_asn_whois` | دالة |
| `يبوهويس_نيت_نيت_جلب_هتب_جسون` | `ipwhois.net.Net.get_http_json` | دالة |
| `يبوهويس_نيت_نيت_جلب_هتب_راو` | `ipwhois.net.Net.get_http_raw` | دالة |
| `يبوهويس_نيت_نيت_جلب_هوست` | `ipwhois.net.Net.get_host` | دالة |
| `يبوهويس_نيت_نيت_جلب_وهويس` | `ipwhois.net.Net.get_whois` | دالة |
| `يبوهويس_نير_NIR_وهويس` | `ipwhois.nir.NIRWhois` | دالة |
| `يبوهويس_نير_NIR_وهويس_بارس_فيلدس` | `ipwhois.nir.NIRWhois.parse_fields` | دالة |
| `يبوهويس_نير_NIR_وهويس_جلب_كونتاكت` | `ipwhois.nir.NIRWhois.get_contact` | دالة |
| `يبوهويس_نير_NIR_وهويس_جلب_نيتس_جبنيك` | `ipwhois.nir.NIRWhois.get_nets_jpnic` | دالة |
| `يبوهويس_نير_NIR_وهويس_جلب_نيتس_كرنيك` | `ipwhois.nir.NIRWhois.get_nets_krnic` | دالة |
| `يبوهويس_نير_NIR_وهويس_لوكوب` | `ipwhois.nir.NIRWhois.lookup` | دالة |
| `يبوهويس_وتيلس_جلب_كاونتريس` | `ipwhois.utils.get_countries` | دالة |
| `يبوهويس_وتيلس_فريد_ادريسيس` | `ipwhois.utils.unique_addresses` | دالة |
| `يبوهويس_وتيلس_فريد_يفيرسين` | `ipwhois.utils.unique_everseen` | دالة |
| `يبوهويس_وتيلس_كالكولات_سيدر` | `ipwhois.utils.calculate_cidr` | دالة |
| `يبوهويس_وتيلس_يبف_4_جينيرات_عشوائي` | `ipwhois.utils.ipv4_generate_random` | دالة |
| `يبوهويس_وتيلس_يبف_4_لستريب_زيروس` | `ipwhois.utils.ipv4_lstrip_zeros` | دالة |
| `يبوهويس_وتيلس_يبف_4_هل_ديفينيد` | `ipwhois.utils.ipv4_is_defined` | دالة |
| `يبوهويس_وتيلس_يبف_6_جينيرات_عشوائي` | `ipwhois.utils.ipv6_generate_random` | دالة |
| `يبوهويس_وتيلس_يبف_6_هل_ديفينيد` | `ipwhois.utils.ipv6_is_defined` | دالة |
| `يبوهويس_وهويس_وهويس` | `ipwhois.whois.Whois` | دالة |
| `يبوهويس_وهويس_وهويس_بارس_فيلدس` | `ipwhois.whois.Whois.parse_fields` | دالة |
| `يبوهويس_وهويس_وهويس_جلب_نيتس_ارين` | `ipwhois.whois.Whois.get_nets_arin` | دالة |
| `يبوهويس_وهويس_وهويس_جلب_نيتس_لاكنيك` | `ipwhois.whois.Whois.get_nets_lacnic` | دالة |
| `يبوهويس_وهويس_وهويس_جلب_نيتس_وثير` | `ipwhois.whois.Whois.get_nets_other` | دالة |
| `يبوهويس_وهويس_وهويس_لوكوب` | `ipwhois.whois.Whois.lookup` | دالة |
| `يبوهويس_يبوهويس_IP_وهويس` | `ipwhois.ipwhois.IPWhois` | دالة |
| `يبوهويس_يبوهويس_IP_وهويس_لوكوب_رداب` | `ipwhois.ipwhois.IPWhois.lookup_rdap` | دالة |
| `يبوهويس_يبوهويس_IP_وهويس_لوكوب_وهويس` | `ipwhois.ipwhois.IPWhois.lookup_whois` | دالة |
| `يبوهويس_يكسبيريمينتال_بولك_لوكوب_رداب` | `ipwhois.experimental.bulk_lookup_rdap` | دالة |
| `يبوهويس_يكسبيريمينتال_جلب_بولك_اسن_وهويس` | `ipwhois.experimental.get_bulk_asn_whois` | دالة |
| `يبوهويس_يكسيبتيونس_ASN_بارس_خطأ` | `ipwhois.exceptions.ASNParseError` | دالة |
| `يبوهويس_يكسيبتيونس_ASN_ريجيستري_خطأ` | `ipwhois.exceptions.ASNRegistryError` | دالة |
| `يبوهويس_يكسيبتيونس_ASN_لوكوب_خطأ` | `ipwhois.exceptions.ASNLookupError` | دالة |
| `يبوهويس_يكسيبتيونس_ASN_وريجين_لوكوب_خطأ` | `ipwhois.exceptions.ASNOriginLookupError` | دالة |
| `يبوهويس_يكسيبتيونس_HTTP_لوكوب_خطأ` | `ipwhois.exceptions.HTTPLookupError` | دالة |
| `يبوهويس_يكسيبتيونس_HTTP_معدل_حد_خطأ` | `ipwhois.exceptions.HTTPRateLimitError` | دالة |
| `يبوهويس_يكسيبتيونس_IP_ديفينيد_خطأ` | `ipwhois.exceptions.IPDefinedError` | دالة |
| `يبوهويس_يكسيبتيونس_أساس_يبوهويس_استثناء` | `ipwhois.exceptions.BaseIpwhoisException` | دالة |
| `يبوهويس_يكسيبتيونس_بلاكليست_خطأ` | `ipwhois.exceptions.BlacklistError` | دالة |
| `يبوهويس_يكسيبتيونس_نيت_خطأ` | `ipwhois.exceptions.NetError` | دالة |
| `يبوهويس_يكسيبتيونس_هوست_لوكوب_خطأ` | `ipwhois.exceptions.HostLookupError` | دالة |
| `يبوهويس_يكسيبتيونس_وهويس_لوكوب_خطأ` | `ipwhois.exceptions.WhoisLookupError` | دالة |
| `يبوهويس_يكسيبتيونس_وهويس_معدل_حد_خطأ` | `ipwhois.exceptions.WhoisRateLimitError` | دالة |
| `يبوهويس_يكسيبتيونس_ينفاليد_نيتورك_وبجيكت` | `ipwhois.exceptions.InvalidNetworkObject` | دالة |
| `يبوهويس_يكسيبتيونس_ينفاليد_ينتيتي_كونتاكت_وبجيكت` | `ipwhois.exceptions.InvalidEntityContactObject` | دالة |
| `يبوهويس_يكسيبتيونس_ينفاليد_ينتيتي_وبجيكت` | `ipwhois.exceptions.InvalidEntityObject` | دالة |
| `يبوهويس_رداب_بوتستراب_URL` | `ipwhois.rdap.BOOTSTRAP_URL` | ثابت |
| `يبوهويس_نيت_ARIN` | `ipwhois.net.ARIN` | ثابت |
| `يبوهويس_نيت_CYMRU_WHOIS` | `ipwhois.net.CYMRU_WHOIS` | ثابت |
| `يبوهويس_نيت_IPV4_DNS_ZONE` | `ipwhois.net.IPV4_DNS_ZONE` | ثابت |
| `يبوهويس_نيت_IPV6_DNS_ZONE` | `ipwhois.net.IPV6_DNS_ZONE` | ثابت |
| `يبوهويس_وتيلس_IP_REGEX` | `ipwhois.utils.IP_REGEX` | ثابت |
| `يبوهويس_يكسبيريمينتال_CYMRU_WHOIS` | `ipwhois.experimental.CYMRU_WHOIS` | ثابت |
