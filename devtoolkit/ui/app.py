# -*- coding: utf-8 -*-
"""DevToolKit-CLI Main TUI Application."""

import sys
import os
import subprocess
import select
import tty
import termios

# ANSI color codes
class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"


def clear_screen():
    """Clear the terminal screen."""
    os.system("clear" if os.name != "nt" else "cls")


def copy_to_clipboard(text: str) -> bool:
    """Copy text to system clipboard."""
    try:
        if sys.platform == "darwin":
            process = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
            process.communicate(text.encode("utf-8"))
        elif sys.platform == "win32":
            process = subprocess.Popen(["clip"], stdin=subprocess.PIPE, shell=True)
            process.communicate(text.encode("utf-8"))
        else:
            # Try xclip, xsel, or wl-copy
            for cmd in [["xclip", "-selection", "clipboard"], ["xsel", "--clipboard"], ["wl-copy"]]:
                try:
                    process = subprocess.Popen(cmd, stdin=subprocess.PIPE)
                    process.communicate(text.encode("utf-8"))
                    return True
                except FileNotFoundError:
                    continue
            return False
        return True
    except Exception:
        return False


# Tool definitions
TOOLS = [
    {
        "category": "🔧 JSON Tools",
        "icon": "📋",
        "items": [
            {"name": "Format JSON", "key": "1", "desc": "Pretty-print JSON with indentation"},
            {"name": "Minify JSON", "key": "2", "desc": "Compress JSON to single line"},
            {"name": "Validate JSON", "key": "3", "desc": "Check JSON validity and structure"},
            {"name": "JSON Path Query", "key": "4", "desc": "Query JSON using dot notation"},
            {"name": "JSON to CSV", "key": "5", "desc": "Convert JSON array to CSV"},
        ]
    },
    {
        "category": "🔄 Encode/Decode",
        "icon": "🔐",
        "items": [
            {"name": "Base64 Encode", "key": "1", "desc": "Encode text to Base64"},
            {"name": "Base64 Decode", "key": "2", "desc": "Decode Base64 to text"},
            {"name": "URL Encode", "key": "3", "desc": "Encode text for URLs"},
            {"name": "URL Decode", "key": "4", "desc": "Decode URL-encoded text"},
            {"name": "HTML Encode", "key": "5", "desc": "Encode HTML entities"},
            {"name": "HTML Decode", "key": "6", "desc": "Decode HTML entities"},
            {"name": "Hex Encode", "key": "7", "desc": "Encode text to hexadecimal"},
            {"name": "Hex Decode", "key": "8", "desc": "Decode hex to text"},
            {"name": "ROT13", "key": "9", "desc": "Apply ROT13 cipher"},
        ]
    },
    {
        "category": "🛡️ Hash & Crypto",
        "icon": "🔑",
        "items": [
            {"name": "All Hashes", "key": "1", "desc": "Calculate MD5/SHA1/SHA256/SHA512"},
            {"name": "MD5 Hash", "key": "2", "desc": "Calculate MD5 hash"},
            {"name": "SHA256 Hash", "key": "3", "desc": "Calculate SHA-256 hash"},
            {"name": "Generate Password", "key": "4", "desc": "Generate random password"},
            {"name": "Generate UUID", "key": "5", "desc": "Generate UUID v4"},
            {"name": "Bulk UUIDs", "key": "6", "desc": "Generate multiple UUIDs"},
            {"name": "Random String", "key": "7", "desc": "Generate random string"},
            {"name": "NanoID", "key": "8", "desc": "Generate short unique ID"},
        ]
    },
    {
        "category": "📝 Text Tools",
        "icon": "✏️",
        "items": [
            {"name": "Word Count", "key": "1", "desc": "Count chars, words, lines"},
            {"name": "To UPPERCASE", "key": "2", "desc": "Convert to uppercase"},
            {"name": "To lowercase", "key": "3", "desc": "Convert to lowercase"},
            {"name": "camelCase", "key": "4", "desc": "Convert to camelCase"},
            {"name": "PascalCase", "key": "5", "desc": "Convert to PascalCase"},
            {"name": "snake_case", "key": "6", "desc": "Convert to snake_case"},
            {"name": "kebab-case", "key": "7", "desc": "Convert to kebab-case"},
            {"name": "Remove Duplicates", "key": "8", "desc": "Remove duplicate lines"},
            {"name": "Sort Lines", "key": "9", "desc": "Sort lines alphabetically"},
            {"name": "Reverse Text", "key": "a", "desc": "Reverse text characters"},
            {"name": "Extract Emails", "key": "b", "desc": "Extract email addresses"},
            {"name": "Extract URLs", "key": "c", "desc": "Extract URLs from text"},
            {"name": "Slugify", "key": "d", "desc": "Convert to URL slug"},
        ]
    },
    {
        "category": "🎨 Color Tools",
        "icon": "🌈",
        "items": [
            {"name": "Color Info", "key": "1", "desc": "Get color details (HEX/RGB/HSL)"},
            {"name": "HEX → RGB", "key": "2", "desc": "Convert HEX to RGB"},
            {"name": "RGB → HEX", "key": "3", "desc": "Convert RGB to HEX"},
            {"name": "HEX → HSL", "key": "4", "desc": "Convert HEX to HSL"},
            {"name": "HSL → HEX", "key": "5", "desc": "Convert HSL to HEX"},
            {"name": "Generate Palette", "key": "6", "desc": "Generate shades from base color"},
            {"name": "Contrast Ratio", "key": "7", "desc": "Calculate WCAG contrast ratio"},
        ]
    },
    {
        "category": "⏰ Time Tools",
        "icon": "🕐",
        "items": [
            {"name": "Current Time", "key": "1", "desc": "Show current timestamp info"},
            {"name": "Timestamp → Date", "key": "2", "desc": "Convert timestamp to date"},
            {"name": "Date → Timestamp", "key": "3", "desc": "Convert date to timestamp"},
            {"name": "Date Difference", "key": "4", "desc": "Calculate days between dates"},
            {"name": "Countdown", "key": "5", "desc": "Countdown to a date"},
            {"name": "Format Duration", "key": "6", "desc": "Format seconds to readable"},
        ]
    },
    {
        "category": "🔍 Regex Tools",
        "icon": "🔎",
        "items": [
            {"name": "Test Regex", "key": "1", "desc": "Test regex pattern against text"},
            {"name": "Extract Matches", "key": "2", "desc": "Extract all regex matches"},
            {"name": "Replace Matches", "key": "3", "desc": "Replace regex matches"},
            {"name": "Common Patterns", "key": "4", "desc": "Show common regex patterns"},
        ]
    },
    {
        "category": "🌐 Network Tools",
        "icon": "📡",
        "items": [
            {"name": "Network Info", "key": "1", "desc": "Show local network info"},
            {"name": "DNS Lookup", "key": "2", "desc": "Resolve hostname to IP"},
            {"name": "IP Info", "key": "3", "desc": "Get IP address details"},
            {"name": "Port Scan", "key": "4", "desc": "Quick port scan"},
            {"name": "Validate IP", "key": "5", "desc": "Validate IP address"},
        ]
    },
    {
        "category": "🔢 Number Tools",
        "icon": "📊",
        "items": [
            {"name": "Any Base → All", "key": "1", "desc": "Convert number to all bases"},
            {"name": "DEC → HEX", "key": "2", "desc": "Decimal to hexadecimal"},
            {"name": "HEX → DEC", "key": "3", "desc": "Hexadecimal to decimal"},
            {"name": "DEC → BIN", "key": "4", "desc": "Decimal to binary"},
            {"name": "BIN → DEC", "key": "5", "desc": "Binary to decimal"},
            {"name": "ASCII Table", "key": "6", "desc": "Display ASCII character table"},
        ]
    },
]


class DevToolkitApp:
    """Main application class for DevToolKit-CLI."""

    def __init__(self):
        self.running = True
        self.current_category = 0
        self.current_tool = 0
        self.in_subtool = False
        self.result_text = ""
        self.input_mode = False
        self.input_buffer = ""
        self.input_prompt = ""
        self.input_callback = None
        self.multi_input = False
        self.input_steps = []
        self.input_values = []
        self.current_input_step = 0

    def run(self):
        """Run the main application loop."""
        clear_screen()
        self.show_banner()
        self.show_main_menu()
        self._main_loop()

    def _main_loop(self):
        """Main input loop."""
        while self.running:
            if self.input_mode:
                self._handle_input()
            else:
                self._handle_navigation()

    def _get_key(self) -> str:
        """Get a single keypress from user."""
        try:
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(fd)
                ch = sys.stdin.read(1)
                if ch == "\x1b":
                    ch2 = sys.stdin.read(1)
                    if ch2 == "[":
                        ch3 = sys.stdin.read(1)
                        if ch3 == "A":
                            return "UP"
                        elif ch3 == "B":
                            return "DOWN"
                        elif ch3 == "C":
                            return "RIGHT"
                        elif ch3 == "D":
                            return "LEFT"
                    return "ESC"
                return ch
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        except Exception:
            return ""

    def _handle_navigation(self):
        """Handle navigation keypresses."""
        key = self._get_key()
        if key == "q" or key == "ESC":
            if self.in_subtool:
                self.in_subtool = False
                clear_screen()
                self.show_banner()
                self.show_main_menu()
            else:
                self.running = False
        elif key == "UP":
            if not self.in_subtool:
                self.current_category = (self.current_category - 1) % len(TOOLS)
                clear_screen()
                self.show_banner()
                self.show_main_menu()
        elif key == "DOWN":
            if not self.in_subtool:
                self.current_category = (self.current_category + 1) % len(TOOLS)
                clear_screen()
                self.show_banner()
                self.show_main_menu()
        elif key == "ENTER" or key == "\r":
            if not self.in_subtool:
                self.in_subtool = True
                clear_screen()
                self.show_banner()
                self.show_tool_menu()
        elif key == "c" and not self.in_subtool:
            # Copy last result
            if self.result_text:
                if copy_to_clipboard(self.result_text):
                    print(f"\n{C.GREEN}✅ Copied to clipboard!{C.RESET}")
                else:
                    print(f"\n{C.YELLOW}⚠️  Clipboard not available{C.RESET}")
        elif key.isdigit() and not self.in_subtool:
            idx = int(key) - 1
            if 0 <= idx < len(TOOLS):
                self.current_category = idx
                clear_screen()
                self.show_banner()
                self.show_main_menu()
        elif key == "h" and not self.in_subtool:
            clear_screen()
            self.show_help()
        elif self.in_subtool:
            # Handle tool selection
            cat = TOOLS[self.current_category]
            for item in cat["items"]:
                if key == item["key"]:
                    self._execute_tool(item["name"])
                    return

    def _handle_input(self):
        """Handle text input mode."""
        key = self._get_key()
        if key == "\r" or key == "\n":
            # Enter - submit input
            print()
            self.input_values.append(self.input_buffer)
            self.input_buffer = ""
            self.current_input_step += 1
            if self.current_input_step >= len(self.input_steps):
                # All inputs collected, execute
                self.input_mode = False
                try:
                    self.input_callback(*self.input_values)
                except Exception as e:
                    print(f"\n{C.RED}❌ Error: {e}{C.RESET}")
                    print(f"\n{C.DIM}Press any key to continue...{C.RESET}")
                    self._get_key()
                    self.in_subtool = False
                    clear_screen()
                    self.show_banner()
                    self.show_main_menu()
            else:
                # Next input
                print(f"\n{C.CYAN}{self.input_steps[self.current_input_step]['prompt']}{C.RESET}", end="")
                sys.stdout.flush()
        elif key == "\x7f" or key == "\x08":
            # Backspace
            if self.input_buffer:
                self.input_buffer = self.input_buffer[:-1]
                print("\b \b", end="")
                sys.stdout.flush()
        elif key == "\x03":
            # Ctrl+C
            self.input_mode = False
            self.in_subtool = False
            clear_screen()
            self.show_banner()
            self.show_main_menu()
        elif key == "ESC":
            self.input_mode = False
            self.in_subtool = False
            clear_screen()
            self.show_banner()
            self.show_main_menu()
        elif len(key) == 1 and ord(key) >= 32:
            self.input_buffer += key
            print(key, end="")
            sys.stdout.flush()

    def show_banner(self):
        """Display the application banner."""
        print(f"""
{C.CYAN}{C.BOLD}╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   🛠️  DevToolKit-CLI v1.0.0                                ║
║   Lightweight Terminal Developer Toolkit                     ║
║   Zero Dependencies • Pure Python Standard Library           ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{C.RESET}
""")

    def show_main_menu(self):
        """Display the main category menu."""
        print(f"{C.BOLD}  📂 Select a Tool Category{C.RESET}")
        print(f"  {'─' * 58}")
        for i, cat in enumerate(TOOLS):
            if i == self.current_category:
                print(f"  {C.BG_BLUE}{C.WHITE} ▶ {cat['category']:50s} {C.RESET}")
            else:
                print(f"    {cat['category']:50s}")
        print(f"  {'─' * 58}")
        print(f"  {C.DIM}↑↓ Navigate  |  Enter Select  |  1-9 Jump  |  H Help  |  Q Quit{C.RESET}")
        if self.result_text:
            print(f"\n  {C.GREEN}💡 Last result available - press C to copy{C.RESET}")

    def show_tool_menu(self):
        """Display the sub-tool menu for selected category."""
        cat = TOOLS[self.current_category]
        print(f"{C.BOLD}  {cat['category']}{C.RESET}")
        print(f"  {'─' * 58}")
        for item in cat["items"]:
            print(f"  {C.YELLOW}[{item['key']}]{C.RESET} {item['name']:25s} {C.DIM}{item['desc']}{C.RESET}")
        print(f"  {'─' * 58}")
        print(f"  {C.DIM}Press key to select tool  |  Q/ESC Back{C.RESET}")

    def show_help(self):
        """Display help information."""
        print(f"""
{C.BOLD}  📖 DevToolKit-CLI Help{C.RESET}
{C.DIM}{'─' * 58}{C.RESET}

  {C.BOLD}Navigation:{C.RESET}
    ↑/↓          Navigate categories
    Enter         Select category / tool
    1-9           Jump to category directly
    Q / ESC       Back / Quit
    C             Copy last result to clipboard
    H             Show this help

  {C.BOLD}Tips:{C.RESET}
    • All tools work with text input or piped data
    • Results can be copied to clipboard with C
    • Supports pipe input: echo 'data' | python -m devtoolkit

  {C.BOLD}Examples:{C.RESET}
    • JSON Format:  Enter JSON text, get pretty-printed output
    • Base64:       Enter text, get Base64 encoded output
    • Hash:         Enter text, get all hash values
    • Color Info:   Enter #FF5733 or 255,87,51

{C.DIM}{'─' * 58}{C.RESET}
  {C.DIM}Press any key to go back...{C.RESET}""")
        self._get_key()
        clear_screen()
        self.show_banner()
        self.show_main_menu()

    def _execute_tool(self, tool_name: str):
        """Execute a specific tool by name."""
        # Import tool modules
        from devtoolkit.tools import (
            json_tools, encode_tools, crypto_tools, text_tools,
            color_tools, time_tools, regex_tools, network_tools, number_tools
        )

        clear_screen()
        print(f"\n{C.BOLD}  🛠️  {tool_name}{C.RESET}")
        print(f"  {'─' * 58}\n")

        try:
            # JSON Tools
            if tool_name == "Format JSON":
                self._request_input("Enter JSON text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{json_tools.format_json(d)}{C.RESET}"))
            elif tool_name == "Minify JSON":
                self._request_input("Enter JSON text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{json_tools.minify_json(d)}{C.RESET}"))
            elif tool_name == "Validate JSON":
                self._request_input("Enter JSON text:", self._run_tool,
                                    lambda d: self._print_result(json_tools.validate_json(d)))
            elif tool_name == "JSON Path Query":
                self._request_multi_input([
                    {"prompt": "Enter JSON text:"},
                    {"prompt": "Enter path (e.g., data.users[0].name):"},
                ], self._run_tool_multi, lambda d, p: print(f"\n{C.GREEN}{json_tools.jsonpath_query(d, p)}{C.RESET}"))
            elif tool_name == "JSON to CSV":
                self._request_input("Enter JSON array:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{json_tools.json_to_csv(d)}{C.RESET}"))

            # Encode/Decode Tools
            elif tool_name == "Base64 Encode":
                self._request_input("Enter text to encode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.base64_encode(d)}{C.RESET}"))
            elif tool_name == "Base64 Decode":
                self._request_input("Enter Base64 to decode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.base64_decode(d)}{C.RESET}"))
            elif tool_name == "URL Encode":
                self._request_input("Enter text to URL-encode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.url_encode(d)}{C.RESET}"))
            elif tool_name == "URL Decode":
                self._request_input("Enter URL-encoded text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.url_decode(d)}{C.RESET}"))
            elif tool_name == "HTML Encode":
                self._request_input("Enter text to HTML-encode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.html_encode(d)}{C.RESET}"))
            elif tool_name == "HTML Decode":
                self._request_input("Enter HTML entities:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.html_decode(d)}{C.RESET}"))
            elif tool_name == "Hex Encode":
                self._request_input("Enter text to hex-encode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.hex_encode(d)}{C.RESET}"))
            elif tool_name == "Hex Decode":
                self._request_input("Enter hex to decode:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.hex_decode(d)}{C.RESET}"))
            elif tool_name == "ROT13":
                self._request_input("Enter text for ROT13:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{encode_tools.rot13(d)}{C.RESET}"))

            # Hash & Crypto
            elif tool_name == "All Hashes":
                self._request_input("Enter text to hash:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{crypto_tools.all_hashes(d)}{C.RESET}"))
            elif tool_name == "MD5 Hash":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}MD5: {crypto_tools.md5_hash(d)}{C.RESET}"))
            elif tool_name == "SHA256 Hash":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}SHA-256: {crypto_tools.sha256_hash(d)}{C.RESET}"))
            elif tool_name == "Generate Password":
                self._request_input("Password length (default 16):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{crypto_tools.generate_password(int(d) if d.strip() else 16)}{C.RESET}"))
            elif tool_name == "Generate UUID":
                print(f"\n{C.GREEN}{crypto_tools.generate_uuid()}{C.RESET}")
                self._wait_and_back()
            elif tool_name == "Bulk UUIDs":
                self._request_input("Count (default 10):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{crypto_tools.generate_bulk_uuids(int(d) if d.strip() else 10)}{C.RESET}"))
            elif tool_name == "Random String":
                self._request_input("Length (default 32):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{crypto_tools.generate_random_string(int(d) if d.strip() else 32)}{C.RESET}"))
            elif tool_name == "NanoID":
                print(f"\n{C.GREEN}{crypto_tools.generate_nanoid()}{C.RESET}")
                self._wait_and_back()

            # Text Tools
            elif tool_name == "Word Count":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.word_count(d)}{C.RESET}"))
            elif tool_name == "To UPPERCASE":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_uppercase(d)}{C.RESET}"))
            elif tool_name == "To lowercase":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_lowercase(d)}{C.RESET}"))
            elif tool_name == "camelCase":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_camelcase(d)}{C.RESET}"))
            elif tool_name == "PascalCase":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_pascalcase(d)}{C.RESET}"))
            elif tool_name == "snake_case":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_snakecase(d)}{C.RESET}"))
            elif tool_name == "kebab-case":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.to_kebabcase(d)}{C.RESET}"))
            elif tool_name == "Remove Duplicates":
                self._request_input("Enter text (one item per line):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.remove_duplicates_lines(d)}{C.RESET}"))
            elif tool_name == "Sort Lines":
                self._request_input("Enter text (one item per line):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.sort_lines(d)}{C.RESET}"))
            elif tool_name == "Reverse Text":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.reverse_text(d)}{C.RESET}"))
            elif tool_name == "Extract Emails":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.extract_emails(d)}{C.RESET}"))
            elif tool_name == "Extract URLs":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.extract_urls(d)}{C.RESET}"))
            elif tool_name == "Slugify":
                self._request_input("Enter text:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{text_tools.slugify(d)}{C.RESET}"))

            # Color Tools
            elif tool_name == "Color Info":
                self._request_input("Enter color (HEX or RGB):", self._run_tool,
                                    lambda d: print(f"\n{color_tools.color_info(d)}"))
            elif tool_name == "HEX → RGB":
                self._request_input("Enter HEX color (#RRGGBB):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{color_tools.hex_to_rgb(d)}{C.RESET}"))
            elif tool_name == "RGB → HEX":
                self._request_input("Enter RGB (R, G, B):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{color_tools.rgb_to_hex(d)}{C.RESET}"))
            elif tool_name == "HEX → HSL":
                self._request_input("Enter HEX color:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{color_tools.hex_to_hsl(d)}{C.RESET}"))
            elif tool_name == "HSL → HEX":
                self._request_input("Enter HSL (H, S%, L%):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{color_tools.hsl_to_hex(d)}{C.RESET}"))
            elif tool_name == "Generate Palette":
                self._request_input("Enter base HEX color:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{color_tools.generate_palette(d)}{C.RESET}"))
            elif tool_name == "Contrast Ratio":
                self._request_multi_input([
                    {"prompt": "Enter first color (HEX):"},
                    {"prompt": "Enter second color (HEX):"},
                ], self._run_tool_multi, lambda c1, c2: print(f"\n{color_tools.contrast_ratio(c1, c2)}"))

            # Time Tools
            elif tool_name == "Current Time":
                print(f"\n{C.GREEN}{time_tools.current_timestamp()}{C.RESET}")
                self._wait_and_back()
            elif tool_name == "Timestamp → Date":
                self._request_input("Enter Unix timestamp:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{time_tools.timestamp_to_date(d)}{C.RESET}"))
            elif tool_name == "Date → Timestamp":
                self._request_input("Enter date (YYYY-MM-DD):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{time_tools.date_to_timestamp(d)}{C.RESET}"))
            elif tool_name == "Date Difference":
                self._request_multi_input([
                    {"prompt": "Enter first date (YYYY-MM-DD):"},
                    {"prompt": "Enter second date (YYYY-MM-DD):"},
                ], self._run_tool_multi, lambda d1, d2: print(f"\n{C.GREEN}{time_tools.date_diff(d1, d2)}{C.RESET}"))
            elif tool_name == "Countdown":
                self._request_input("Enter target date (YYYY-MM-DD):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{time_tools.countdown(d)}{C.RESET}"))
            elif tool_name == "Format Duration":
                self._request_input("Enter seconds:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{time_tools.format_duration(d)}{C.RESET}"))

            # Regex Tools
            elif tool_name == "Test Regex":
                self._request_multi_input([
                    {"prompt": "Enter regex pattern:"},
                    {"prompt": "Enter test text:"},
                ], self._run_tool_multi, lambda p, t: print(f"\n{regex_tools.test_regex(p, t)}"))
            elif tool_name == "Extract Matches":
                self._request_multi_input([
                    {"prompt": "Enter regex pattern:"},
                    {"prompt": "Enter text:"},
                ], self._run_tool_multi, lambda p, t: print(f"\n{C.GREEN}{regex_tools.extract_with_regex(p, t)}{C.RESET}"))
            elif tool_name == "Replace Matches":
                self._request_multi_input([
                    {"prompt": "Enter regex pattern:"},
                    {"prompt": "Enter replacement:"},
                    {"prompt": "Enter text:"},
                ], self._run_tool_multi, lambda p, r, t: print(f"\n{C.GREEN}{regex_tools.replace_with_regex(p, r, t)}{C.RESET}"))
            elif tool_name == "Common Patterns":
                print(f"\n{C.GREEN}{regex_tools.common_regex_patterns()}{C.RESET}")
                self._wait_and_back()

            # Network Tools
            elif tool_name == "Network Info":
                print(f"\n{C.GREEN}{network_tools.network_info()}{C.RESET}")
                self._wait_and_back()
            elif tool_name == "DNS Lookup":
                self._request_input("Enter hostname:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{network_tools.dns_lookup(d)}{C.RESET}"))
            elif tool_name == "IP Info":
                self._request_input("Enter IP address:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{network_tools.ip_info(d)}{C.RESET}"))
            elif tool_name == "Port Scan":
                self._request_input("Enter host to scan:", self._run_tool,
                                    lambda d: print(f"\n{network_tools.port_scan(d)}"))
            elif tool_name == "Validate IP":
                self._request_input("Enter IP address:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{network_tools.validate_ip(d)}{C.RESET}"))

            # Number Tools
            elif tool_name == "Any Base → All":
                self._request_input("Enter number (any base):", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{number_tools.any_to_all(d)}{C.RESET}"))
            elif tool_name == "DEC → HEX":
                self._request_input("Enter decimal number:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{number_tools.dec_to_hex(d)}{C.RESET}"))
            elif tool_name == "HEX → DEC":
                self._request_input("Enter hex number:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{number_tools.hex_to_dec(d)}{C.RESET}"))
            elif tool_name == "DEC → BIN":
                self._request_input("Enter decimal number:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{number_tools.dec_to_bin(d)}{C.RESET}"))
            elif tool_name == "BIN → DEC":
                self._request_input("Enter binary number:", self._run_tool,
                                    lambda d: print(f"\n{C.GREEN}{number_tools.bin_to_dec(d)}{C.RESET}"))
            elif tool_name == "ASCII Table":
                print(f"\n{C.GREEN}{number_tools.ascii_table()}{C.RESET}")
                self._wait_and_back()

            else:
                print(f"\n{C.YELLOW}⚠️  Tool not implemented: {tool_name}{C.RESET}")
                self._wait_and_back()

        except Exception as e:
            print(f"\n{C.RED}❌ Error: {e}{C.RESET}")
            self._wait_and_back()

    def _request_input(self, prompt, callback, processor):
        """Request single input from user."""
        self.input_mode = True
        self.input_steps = [{"prompt": prompt}]
        self.input_values = []
        self.current_input_step = 0
        self.input_callback = lambda data: processor(data)
        print(f"{C.CYAN}{prompt}{C.RESET}", end="")
        sys.stdout.flush()

    def _request_multi_input(self, steps, callback, processor):
        """Request multiple inputs from user."""
        self.input_mode = True
        self.input_steps = steps
        self.input_values = []
        self.current_input_step = 0
        self.input_callback = lambda *args: processor(*args)
        print(f"{C.CYAN}{steps[0]['prompt']}{C.RESET}", end="")
        sys.stdout.flush()

    def _run_tool(self, data):
        """Execute single-input tool and wait."""
        self.input_callback(data)
        self.result_text = data
        self._wait_and_back()

    def _run_tool_multi(self, *args):
        """Execute multi-input tool and wait."""
        self.input_callback(*args)
        self.result_text = str(args[-1])
        self._wait_and_back()

    def _print_result(self, result):
        """Print result dict nicely."""
        print(f"\n{C.GREEN}")
        for k, v in result.items():
            print(f"  {k}: {v}")
        print(C.RESET)

    def _wait_and_back(self):
        """Wait for keypress and go back to tool menu."""
        print(f"\n{C.DIM}{'─' * 58}")
        print(f"  Press any key to go back  |  C Copy result  |  Q Quit{C.RESET}")
        key = self._get_key()
        if key == "c" and self.result_text:
            if copy_to_clipboard(self.result_text):
                print(f"\n{C.GREEN}✅ Copied to clipboard!{C.RESET}")
            else:
                print(f"\n{C.YELLOW}⚠️  Clipboard not available{C.RESET}")
            self._wait_and_back()
        elif key == "q":
            self.running = False
        else:
            self.in_subtool = True
            clear_screen()
            self.show_banner()
            self.show_tool_menu()
