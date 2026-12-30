from common.common import ask
from common.reliability import with_retry

class PretendError(Exception):
    status_code = 503

tries = 0;

def pretend_api():
    global tries
    tries += 1
    if tries < 2:
        raise PretendError("Server is busy. Try again later.")
    return "It worked on retry #" + str(tries)

print(with_retry(pretend_api))
print(with_retry(lambda: ask("What is the capital of France?", max_tokens=50), max_tries=3).output_text)