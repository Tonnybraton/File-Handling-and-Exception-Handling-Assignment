
def process_file():
    filename = input("Enter the filename to read: ")

    try:
        # Try to open and read the input file
        with open(filename, 'r') as infile:
            content = infile.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new output file name
        output_file = "modified_" + filename

        # Write modified content to new file
        with open(output_file, 'w') as outfile:
            outfile.write(modified_content)

        print(f"\n✅ File processed successfully!")
        print(f"Modified version saved as: {output_file}")

    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


process_file()
