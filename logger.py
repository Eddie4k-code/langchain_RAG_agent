class Colors:
    PURPLE = "\033[95m"
    CYAN = "\033[96m"
    DARKCYAN = "\033[36m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    END = "\033[0m"


class Logger:
    @staticmethod
    def log_info(message: str, color: str = Colors.CYAN):
        print(f"{color}[INFO]{Colors.END} {message}")

    @staticmethod
    def log_success(message: str, color: str = Colors.GREEN):
        print(f"{color}[SUCCESS]{Colors.END} {message}")

    @staticmethod
    def log_error(message: str, color: str = Colors.RED):
        print(f"{color}[ERROR]{Colors.END} {message}")

    @staticmethod
    def log_warning(message: str, color: str = Colors.YELLOW):
        print(f"{color}[WARNING]{Colors.END} {message}")

    @staticmethod
    def log_header(message: str, color: str = Colors.BOLD + Colors.BLUE):
        print(f"{color}{message}{Colors.END}")