"""Static text checks only; not a Verilog-A parser or compiler."""
import argparse
def validate(path):
    text=open(path,encoding="utf-8").read()
    checks={"constants_include":'include "constants.vams"' in text,
      "disciplines_include":'include "disciplines.vams"' in text,
      "module_declaration":"module " in text,"analog_block":"analog begin" in text,
      "module_termination":"endmodule" in text,"contribution_operator":"<+" in text}
    return {"path":path,"checks":checks,"static_check_pass":all(checks.values()),
      "qualification":"static_text_check_only"}
def main():
    p=argparse.ArgumentParser(); p.add_argument("veriloga"); a=p.parse_args(); print(validate(a.veriloga))
if __name__=="__main__": main()
