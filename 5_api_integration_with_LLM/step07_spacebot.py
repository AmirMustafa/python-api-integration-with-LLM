from common.common import ask
from common.system_instructions import SPACEBOT

print("Q1: ", ask("Why is Mars Red?", system=SPACEBOT).output_text)
print("\nQ2: ", ask("How do I cook biryani?", system=SPACEBOT).output_text)