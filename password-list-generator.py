#!/usr/bin/env python3

import argparse
import itertools
from typing import List, Set


def generate_password_variations(names: List[str]) -> Set[str]:
    passwords = set()
    
    months = [
        'january', 'february', 'march', 'april', 'may', 'june',
        'july', 'august', 'september', 'october', 'november', 'december',
        'jan', 'feb', 'mar', 'apr', 'may', 'jun',
        'jul', 'aug', 'sep', 'oct', 'nov', 'dec'
    ]
    
    current_year = 2025
    years = [str(year) for year in range(current_year - 4, current_year + 2)]
    years.extend([str(year)[-2:] for year in range(current_year - 4, current_year + 2)])
    
    seasons = ['spring', 'summer', 'fall', 'autumn', 'winter']
    
    special_chars = ['!', '@', '#', '$', '123', '1', '12', '1234']
    
    common_suffixes = ['123', '1', '12', '!', '@']
    
    print(f"Generating variations for {len(names)} names...")
    
    for name in names:
        name_clean = name.strip().lower()
        if not name_clean:
            continue
            
        passwords.add(name_clean)
        passwords.add(name_clean.capitalize())
        passwords.add(name_clean.upper())
        
        for month in months:
            passwords.add(f"{name_clean}{month}")
            passwords.add(f"{name_clean}{month.capitalize()}")
            passwords.add(f"{name_clean.capitalize()}{month}")
            passwords.add(f"{name_clean.capitalize()}{month.capitalize()}")
            passwords.add(f"{month}{name_clean}")
            passwords.add(f"{month.capitalize()}{name_clean.capitalize()}")
        
        for year in years:
            passwords.add(f"{name_clean}{year}")
            passwords.add(f"{name_clean.capitalize()}{year}")
            passwords.add(f"{year}{name_clean}")
            passwords.add(f"{year}{name_clean.capitalize()}")
        
        for season in seasons:
            passwords.add(f"{name_clean}{season}")
            passwords.add(f"{name_clean}{season.capitalize()}")
            passwords.add(f"{name_clean.capitalize()}{season}")
            passwords.add(f"{name_clean.capitalize()}{season.capitalize()}")
            passwords.add(f"{season}{name_clean}")
            passwords.add(f"{season.capitalize()}{name_clean.capitalize()}")
        
        for char in special_chars:
            passwords.add(f"{name_clean}{char}")
            passwords.add(f"{name_clean.capitalize()}{char}")
            passwords.add(f"{char}{name_clean}")
            passwords.add(f"{char}{name_clean.capitalize()}")
            
            for year in years:
                passwords.add(f"{char}{name_clean}{year}")
                passwords.add(f"{name_clean}{char}{year}")
                passwords.add(f"{name_clean.capitalize()}{char}{year}")
                passwords.add(f"{char}{name_clean.capitalize()}{year}")
            
            for month in months:
                passwords.add(f"{name_clean}{month}")
                passwords.add(f"{name_clean}{char}{month}")
                passwords.add(f"{name_clean.capitalize()}{char}{month}")
                passwords.add(f"{name_clean}{month}{year}")
                passwords.add(f"{name_clean}{char}{month}{year}")
                passwords.add(f"{name_clean.capitalize()}{char}{month}{year}")

        
        for month in months[:12]:
            for year in years[:5]:
                passwords.add(f"{name_clean}{month}{year}")
                passwords.add(f"{name_clean.capitalize()}{month.capitalize()}{year}")
                passwords.add(f"{name_clean}{year}{month}")
        
        leet_mappings = [
            {'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5'},
            {'a': '@', 'i': '!', 's': '$'},
            {'t': '7', 'l': '1', 'g': '9'},
        ]
        
        for mapping in leet_mappings:
            leet_name = name_clean
            for char, replacement in mapping.items():
                leet_name = leet_name.replace(char, replacement)
            
            if leet_name != name_clean:
                passwords.add(leet_name)
                passwords.add(leet_name.capitalize())
                passwords.add(leet_name.upper())
                
                for suffix in common_suffixes:
                    passwords.add(f"{leet_name}{suffix}")
                    passwords.add(f"{leet_name.capitalize()}{suffix}")
                
                for year in years[:4]:
                    passwords.add(f"{leet_name}{year}")
                    passwords.add(f"{leet_name.capitalize()}{year}")
    
    return passwords


def main():
    parser = argparse.ArgumentParser(
        description='Generate a password list from a list of names'
    )
    parser.add_argument(
        '-i', '--input',
        type=str,
        help='Input file containing names (one per line)'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        default='password_list.txt',
        help='Output file for the generated list (default: password_list.txt)'
    )
    parser.add_argument(
        '-n', '--names',
        nargs='+',
        help='Names to process (space-separated)'
    )
    
    args = parser.parse_args()
    
    names = []
    
    if args.input:
        try:
            with open(args.input, 'r', encoding='utf-8') as f:
                names.extend([line.strip() for line in f if line.strip()])
            print(f"Loaded {len(names)} names from {args.input}")
        except FileNotFoundError:
            print(f"Error: Input file '{args.input}' not found")
            return
        except Exception as e:
            print(f"Error reading input file: {e}")
            return
    
    if args.names:
        names.extend(args.names)
    
    if not names:
        print("Error: No names provided. Use -i for input file or -n for direct names")
        print("\nExample usage:")
        print("  python password_list_generator.py -n john sarah michael")
        print("  python password_list_generator.py -i names.txt -o list.txt")
        return
    
    print(f"\nProcessing {len(names)} unique names...")
    passwords = generate_password_variations(names)
    
    try:
        with open(args.output, 'w', encoding='utf-8') as f:
            for password in sorted(passwords):
                f.write(f"{password}\n")
        
        print(f"\nSuccess!")
        print(f"Generated {len(passwords):,} password variations")
        print(f"Saved to: {args.output}")
        
    except Exception as e:
        print(f"Error writing output file: {e}")


if __name__ == "__main__":
    main()
