import argparse
import json
import csv
from model_client import ModelClient
from evaluator import evaluate_answer
from tabulate import tabulate

def main():
    parser = argparse.ArgumentParser(description="Mechanical Engineering LLM Eval Benchmark")
    parser.add_argument("--models", nargs="+", default=["gpt-3.5-turbo", "gpt-4"], help="List of models to evaluate")
    parser.add_argument("--questions", default="questions.json", help="Path to questions JSON file")
    parser.add_argument("--output", default="results.csv", help="Path to output CSV file")
    args = parser.parse_args()

    # Load questions
    with open(args.questions, "r", encoding="utf-8") as f:
        data = json.load(f)
        questions = data.get("questions", [])

    client = ModelClient()
    results = []

    # Run evaluation
    for model in args.models:
        print(f"Evaluating model: {model}...")
        model_score = 0
        
        for q in questions:
            q_id = q["id"]
            prompt = q["question"]
            gold = q["gold_answer"]
            keywords = q["keywords"]
            
            predicted = client.generate_answer(model, prompt)
            eval_result = evaluate_answer(predicted, keywords)
            score = eval_result["score"]
            reason = eval_result["reason"]
            
            model_score += score
            
            results.append({
                "Model": model,
                "Question_ID": q_id,
                "Score": score,
                "Reason": reason,
                "Predicted": predicted,
                "Gold": gold
            })
            
    # Write to CSV
    if results:
        fieldnames = ["Model", "Question_ID", "Score", "Reason", "Predicted", "Gold"]
        with open(args.output, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for r in results:
                writer.writerow(r)
        print(f"Results saved to {args.output}\n")

    # Print summary
    summary = {}
    for r in results:
        m = r["Model"]
        summary[m] = summary.get(m, 0) + r["Score"]
        
    summary_data = [[m, f"{s}/{len(questions)}", f"{(s/len(questions))*100:.1f}%"] for m, s in summary.items()]
    print("### Summary Results ###")
    print(tabulate(summary_data, headers=["Model", "Score", "Accuracy"], tablefmt="grid"))

if __name__ == "__main__":
    main()
