import argparse
import sys
from graph import app
from pptx import Presentation

def main():
    parser = argparse.ArgumentParser(description="Generate a PPTX presentation from a topic.")
    parser.add_argument("topic", help="The topic of the presentation")
    
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()
    
    print(f"Starting generation for topic: {args.topic}")
    
    try:
        final_state = app.invoke({"topic": args.topic})
        pptx_path = final_state.get("pptx_file_path")
        
        if pptx_path:
            print(f"\nSuccessfully generated presentation at: {pptx_path}")
        else:
            print("\nFailed to generate presentation (no output path returned).")
            
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
