from gmail_client import get_latest_emails
from summariser import summarize
from writer import write_to_markdown


def main():
    """
    Entry point of the application.

    Flow:
    1. Fetch emails
    2. For each email → generate summary
    3. Print results
    """

    # Step 1: Get filtered ByteByteGo and Pragmatic engineer emails
    emails = get_latest_emails()

    # If no emails found
    if not emails:
        print("❌ No ByteByteGo or Pragmatic Engineer emails found")
        return

    processed_emails = []
    # Step 2: Process each email
    for i, email in enumerate(emails):
        # Step 3: Call AI summarizer
        summary = summarize(email)

        # Step 4: Print output
        processed_emails.append({
        "source": "Article " + str(i+1),
        "summary": summary
        })

        print("Email summarised for Article: ", str(i+1))

    # Write everything to markdown
    write_to_markdown(processed_emails)


# Standard Python entry point
if __name__ == "__main__":
    main()