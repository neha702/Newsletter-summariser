def write_to_markdown(emails):
    """
    Writes all summarized newsletters into a markdown file.
    """

    filename = "digest.md"

    with open(filename, "w", encoding="utf-8") as f:
        # Title
        f.write("# 🗞 AI Newsletter Digest\n\n")

        # Loop through each email
        for i, email in enumerate(emails):
            source = email["source"]
            summary = email["summary"]

            # Section header
            f.write(f"## 📩 {source} ({i+1})\n\n")

            # Summary content (already bullet points from AI)
            f.write(summary + "\n\n")

            # Separator
            f.write("---\n\n")

    print(f"✅ Digest written to {filename}")