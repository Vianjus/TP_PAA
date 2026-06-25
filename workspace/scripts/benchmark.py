import subprocess
import os
import csv
import re

def run_method(method, input_file):
    # O makefile está na raiz do workspace, executamos de lá
    # O input_file é apenas o nome do arquivo, o makefile já adiciona 'data/'
    cmd = ["make", "run", method, input_file]
    try:
        # Timeout curto pois os exemplos costumam ser pequenos
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        output = result.stdout
        
        # Regex para extrair dados
        profit = re.search(r"Maximum profit: ([\d.]+)", output)
        exec_time = re.search(r"Execution time: ([\d.]+)", output)
        nodes = re.search(r"Nodes visited: (\d+)", output)
        
        return {
            "method": method,
            "profit": profit.group(1) if profit else "0",
            "time": exec_time.group(1) if exec_time else "0",
            "nodes": nodes.group(1) if nodes else "N/A"
        }
    except subprocess.TimeoutExpired:
        return {"method": method, "profit": "TIMEOUT", "time": "TIMEOUT", "nodes": "TIMEOUT"}
    except Exception as e:
        print(f"Error running {method} on {input_file}: {e}")
        return None

def main():
    methods = ["dynamicProg", "backtracking", "branchBound"]
    data_dir = "data"
    results_file = "results_examples.csv"
    
    # Pega apenas os arquivos exampleXX.txt
    instances = sorted([f for f in os.listdir(data_dir) if f.startswith("example") and f.endswith(".txt")])
    
    print(f"Found {len(instances)} example instances.")
    
    with open(results_file, 'w', newline='') as csvfile:
        fieldnames = ['instance', 'method', 'profit', 'time', 'nodes']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for inst in instances:
            print(f"Processing {inst}...")
            for method in methods:
                res = run_method(method, inst)
                if res:
                    writer.writerow({
                        "instance": inst,
                        "method": res["method"],
                        "profit": res["profit"],
                        "time": res["time"],
                        "nodes": res["nodes"]
                    })
    print(f"Done! Results saved to {results_file}")

if __name__ == "__main__":
    main()
