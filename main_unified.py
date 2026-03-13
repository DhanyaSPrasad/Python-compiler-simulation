from lexer_unified import lexer
from parser_unified import parser

def print_header():
    print("=" * 70)
    print("    Python String Operations Validator")
    print("    Using Context-Free Grammar (PLY Tools)")
    print("=" * 70)
    print()

def print_examples():
    print("Supported Operations:")
    print("  • String Initialization:  variable = \"string\"")
    print("  • upper()                 - Convert to uppercase")
    print("  • replace(old, new)       - Replace all occurrences")
    print("  • replace(old, new, count) - Replace with limit")
    print("  • split(delimiter)         - Split string")
    print("  • split(delimiter, count)  - Split with limit")
    print("  • startswith(prefix)      - Check if starts with prefix-a string or a tuple of strings")
    print("  • startswith(prefix, start, end) - Check with range")
    print()

def main():
    print_header()
    print_examples()
    
    print("Examples:")
    print('  text = "hello world"')
    print('  myStr.upper()')
    print('  word.replace("a", "b")')
    print('  text.split(",")')
    print('  name.startswith("Mr")')
    print('  "literal".startswith("lit")')
    print()
    
    while True:
        try:
            data = input("Enter statement (or 'quit' to exit): ").strip()
            
            if not data:
                continue
                
            if data.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye!")
                break
                
        except (EOFError, KeyboardInterrupt):
            print("\n\nExiting...")
            break

        print(f"\nProcessing: {data}")
        print("-" * 70)
        
        parser.success = True
        result = parser.parse(data, lexer=lexer, debug=False)

        if parser.success:
            print(f"\n>>> Status: ACCEPTED\n")
        else:
            print(f"\n>>> Status: REJECTED\n")

if __name__ == "__main__":
    main()
