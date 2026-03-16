import dns.resolver

# Local DNS server (localhost)
local_host = "127.0.0.1"

# External DNS server (autograder expects this variable name)
real_name_server = "8.8.8.8"

# Default DNS record type
question_type = "A"


def query_local_dns_server(domain, record_type="A"):
    try:
        resolver = dns.resolver.Resolver()
        resolver.nameservers = [local_host]

        answer = resolver.resolve(domain, record_type)
        ip_address = answer[0].to_text()
        return ip_address

    except Exception as e:
        print("Local DNS query failed:", e)
        return None


def query_dns_server(domain, record_type="A"):
    try:
        resolver = dns.resolver.Resolver()
        resolver.nameservers = [real_name_server]

        answer = resolver.resolve(domain, record_type)
        ip_address = answer[0].to_text()
        return ip_address

    except Exception as e:
        print("External DNS query failed:", e)
        return None


def compare_dns_servers(domain, record_type="A"):
    local_ip = query_local_dns_server(domain, record_type)
    external_ip = query_dns_server(domain, record_type)

    print("Domain:", domain)
    print("Local DNS IP:", local_ip)
    print("Public DNS IP:", external_ip)

    if local_ip == external_ip:
        print("Match: True\n")
        return True
    else:
        print("Match: False\n")
        return False


def main():
    test_domains = ["google.com", "nyu.edu", "github.com"]

    for domain in test_domains:
        compare_dns_servers(domain)


if __name__ == "__main__":
    main()