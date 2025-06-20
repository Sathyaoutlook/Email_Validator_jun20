import re
import smtplib
import dns.resolver

def is_valid_format(email):
   
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email)

def domain_has_mx(domain):
    try:
        records = dns.resolver.resolve(domain, 'MX')
        return len(records) > 0
    except Exception:
        return False

def smtp_check(email):
    domain = email.split('@')[1]
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_host = str(mx_records[0].exchange)
        server = smtplib.SMTP(timeout=10)
        server.connect(mx_host)
        server.helo(server.local_hostname)
        server.mail('me@example.com')
        code, message = server.rcpt(email)
        server.quit()
        return code == 250
    except Exception as e:
        print(f"SMTP check failed: {e}")
        return False

def main():
    email = input("Enter email to validate: ")
    
    if not is_valid_format(email):
        print("❌ Invalid format.")
        return

    domain = email.split('@')[1]
    if not domain_has_mx(domain):
        print("❌ Domain does not accept email (no MX record).")
        return

    print("✅ Format and MX record are valid.")

    exists = smtp_check(email)
    if exists:
        print("✅ Email exists on SMTP server!")
    else:
        print("⚠️ Cannot confirm existence (blocked or rejected).")

if __name__ == "__main__":
    main()
