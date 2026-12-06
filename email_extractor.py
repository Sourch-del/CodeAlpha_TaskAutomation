import re
import os

def extract_emails(input_file, output_file):
    # Create a sample input file automatically if it does not exist
    if not os.path.exists(input_file):
        sample_text = (
            "Hello team,\n"
            "Please contact support@codealpha.tech for internship queries.\n"
            "You can also reach out to hr.department@example.com or john.doe99@gmail.com.\n"
            "Invalid emails like user@.com or admin@domain should be ignored.\n"
            "Regards,\n"
            "Admin (admin_desk@company.org)"
        )
        with open(input_file, "w", encoding="utf-8") as file:
            file.write(sample_text)
        print(f"Sample file '{input_file}' created with test content.\n")

    # Read content from the input .txt file
    with open(input_file, "r", encoding="utf-8") as file:
        content = file.read()

    # Regular expression pattern for matching valid email addresses
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    extracted_emails = re.findall(email_pattern, content)

    # Remove duplicates while preserving order
    unique_emails = list(dict.fromkeys(extracted_emails))

    # Save extracted email addresses to the output file
    with open(output_file, "w", encoding="utf-8") as file:
        if unique_emails:
            for email in unique_emails:
                file.write(email + "\n")
        else:
            file.write("No email addresses found.\n")

    # Display summary in console
    print("=== Email Extraction Complete ===")
    print(f"Total unique emails found: {len(unique_emails)}")
    for idx, email in enumerate(unique_emails, start=1):
        print(f"{idx}. {email}")
    print(f"\nResults have been saved to '{output_file}'.")

if __name__ == "__main__":
    INPUT_FILENAME = "sample_text.txt"
    OUTPUT_FILENAME = "extracted_emails.txt"
    extract_emails(INPUT_FILENAME, OUTPUT_FILENAME)