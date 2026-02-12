import sys
import time
from main import agent 

def start_ark(Config: dict = None):
    if not Config:
        raise Exception('Config Not Found')
    # ANSI Colors
    CYAN = "\033[36m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"
    RESET = "\033[0m"
    BOLD = "\033[1m"

    header = f"""
    {CYAN}▞▚{RESET} {BOLD}ARK_CORE v1.0{RESET}
    {GRAY}▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔▔{RESET}
    {CYAN}❯{RESET} {WHITE}AUTHOR:{RESET} SALEHIN
    {CYAN}❯{RESET} {WHITE}GITHUB:{RESET} https://github.com/Salehin-07
    {CYAN}❯{RESET} {WHITE}PORTFOLIO:{RESET} https://mdsalehin.netlify.app
    {CYAN}❯{RESET} {WHITE}STATUS:{RESET} \033[32mREADY_TO_BUILD\033[0m
    {CYAN}❯{RESET} {WHITE}ACCESS:{RESET} \033[31mUNRESTRICTED\033[0m
    {GRAY}___________________________________{RESET}
    """
    print(header)

    # Simulated system check
    sys.stdout.write(f" {GRAY}Initializing Ark...{RESET}")
    sys.stdout.flush()
    time.sleep(1)
    print(f"\r {CYAN}●{RESET} {BOLD}ARK ONLINE{RESET}\n")
    print(f"\r {CYAN}●{RESET} {BOLD}TYPE 'EXIT' TO QUIT{RESET}\n")
    # The Persistent Input Prompt
    while True:
        try:
            cmd = input(f"{CYAN}ARK-SH{RESET} {GRAY}❯{RESET} ")
            if cmd.lower() in ['exit', 'quit']:
                print(f"{GRAY}Shutting down...{RESET}")
                break
            elif cmd.strip():
                print(f" {GRAY}Processing: {cmd}...{RESET}\n")
                res = agent.invoke({"messages":[('user',cmd)]}, config=Config)
                print(f"{BOLD}{res['structured_response'].MainResponse}{RESET}")
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\r {BOLD}{str(e)}{RESET}\n")



if __name__ == "__main__":
    config = {"configurable": {"thread_id": "1"}}
    start_ark(config)