# python3 multi_yaml_loader.py \
# --input multi_yaml_global.yaml multi_yaml_project.yaml multi_yaml_data.yaml \
# --output output.auto.ftvars

import argparse
import yaml

def pyParameters():
    parser = argparse.ArgumentParser(description='Parameters parser.')

    parser.add_argument(
        "--input", 
        nargs="*", 
        type=str,
        default=[]
    )
    parser.add_argument(
        "--output", type=str
    )
    args = parser.parse_args()
    return args.input, args.output


if __name__ == "__main__":
    input_value, output_value = pyParameters()
    data = {}
    for file in input_value:
        with open(file, 'r') as f:
            data.update(yaml.safe_load(f))
    

    print(data)
