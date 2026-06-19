import os
import json
import pandas as pd
from dotenv import load_dotenv

from app.prompts import advanced_prompt, basic_prompt
from app.model_service import HuggingFaceEmailModel
from app.evaluator import evaluate_email
from data.test_scenarios import TEST_SCENARIOS

load_dotenv()


def run_model(strategy_name, model_name, prompt_builder):
    model = HuggingFaceEmailModel(model_name)
    results = []

    for i, scenario in enumerate(TEST_SCENARIOS, start=1):
        prompt = prompt_builder(
            scenario["intent"],
            scenario["facts"],
            scenario["tone"]
        )

        generated = model.generate(prompt)

        scores = evaluate_email(
            generated,
            scenario["facts"],
            scenario["tone"]
        )

        results.append({
            "scenario_id": i,
            "strategy": strategy_name,
            "model": model_name,
            "intent": scenario["intent"],
            "tone": scenario["tone"],
            "generated_email": generated,
            "reference_email": scenario["reference"],
            **scores
        })

    return results


def main():
    model_a = os.getenv("MODEL_A", "google/flan-t5-base")
    model_b = os.getenv("MODEL_B", "google/flan-t5-small")

    all_results = []

    all_results.extend(
        run_model(
            "Advanced Prompt: Role-Playing + Few-Shot + Rules",
            model_a,
            advanced_prompt
        )
    )

    all_results.extend(
        run_model(
            "Basic Prompt",
            model_b,
            basic_prompt
        )
    )

    df = pd.DataFrame(all_results)

    os.makedirs("outputs", exist_ok=True)

    df.to_csv("outputs/evaluation_results.csv", index=False)

    summary = {
        "metrics": {
            "fact_recall": "Measures whether required facts are included in the generated email.",
            "tone_accuracy": "Measures whether the email matches the requested tone using tone-specific signals and structure.",
            "conciseness_fluency": "Measures whether the email is concise and readable."
        },
        "average_scores": df.groupby(["strategy", "model"])[
            ["fact_recall", "tone_accuracy", "conciseness_fluency", "overall"]
        ].mean().round(2).reset_index().to_dict(orient="records")
    }

    with open("outputs/evaluation_summary.json", "w") as f:
        json.dump(summary, f, indent=4)

    print("Evaluation completed.")
    print(df.groupby(["strategy", "model"])[
        ["fact_recall", "tone_accuracy", "conciseness_fluency", "overall"]
    ].mean().round(2))


if __name__ == "__main__":
    main()