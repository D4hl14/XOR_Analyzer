import sys
import os

def main():
    # Check if the correct number of arguments is provided
    if len(sys.argv) != 4:
        print("Usage: python xor_analyzer.py <plaintext_file> <ciphertext_file> <output_file>")
        sys.exit(1)

    # Assign command line arguments to variables
    plaintext_path = sys.argv[1]
    ciphertext_path = sys.argv[2]
    output_path = sys.argv[3]

    # Verify if the input files exist before processing
    if not os.path.exists(plaintext_path):
        print(f"Error: Plaintext file '{plaintext_path}' not found.")
        sys.exit(1)
    if not os.path.exists(ciphertext_path):
        print(f"Error: Ciphertext file '{ciphertext_path}' not found.")
        sys.exit(1)

    print("\nProcessing files... Please wait.")

    try:
        # Open files in binary mode
        with open(plaintext_path, "rb") as f_plain, \
             open(ciphertext_path, "rb") as f_cipher, \
             open(output_path, "wb") as f_out:
            
            bytes_processed = 0
            
            while True:
                byte_plain = f_plain.read(1)
                byte_cipher = f_cipher.read(1)
                
                # Stop processing when either file reaches the end
                if not byte_plain or not byte_cipher:
                    break
                
                # Perform the XOR operation byte by byte
                xor_result = bytes([byte_plain[0] ^ byte_cipher[0]])
                f_out.write(xor_result)
                
                bytes_processed += 1
                
        print("Analysis completed successfully!")
        print(f"Total bytes processed: {bytes_processed}")
        print(f"Output saved to: {output_path}")
        
    except Exception as e:
        print(f"An error occurred during processing: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
