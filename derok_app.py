import random
import re
import math

# DeRok AI Assist Application
# This file will contain the logic for plagiarism and AI detection analysis.

def analyze_plagiarism(text: str) -> dict:
    """
    Simulates a plagiarism analysis of the given text.

    Args:
        text: The text to analyze.

    Returns:
        A dictionary containing the analysis results.
    """
    # Split text into sentences for analysis. A simple regex is fine for simulation.
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    if not sentences:
        return {
            "similarity_score": 0,
            "matched_sources": [],
            "annotated_text_indices": [],
            "plagiarism_risk_score": 0,
        }

    num_sentences = len(sentences)
    sources_db = [
        "The Future of Machine Learning: A Decade in Review, Journal of Artificial Intelligence Research, 2022",
        "Economic Models of Renewable Energy Adoption, Global Economic Review, 2020",
        "A Comparative Study of 21st-Century Literary Tropes, Modern Literature Quarterly, 2019",
        "The Psychology of Decision Making Under Uncertainty, Behavioral Science Journal, 2023",
        "Advancements in Nanotechnology and Materials Science, Nature Materials, 2021"
    ]

    # Decide how many sentences to flag as plagiarized
    num_plagiarized_sentences = random.randint(math.ceil(num_sentences * 0.1), math.ceil(num_sentences * 0.5))
    plagiarized_indices = sorted(random.sample(range(num_sentences), k=num_plagiarized_sentences))

    matched_sources = []
    annotated_text_indices = [None] * num_sentences

    # Group plagiarized sentences into sources
    source_count = random.randint(2, 4)
    indices_per_source = [[] for _ in range(source_count)]
    for i, idx in enumerate(plagiarized_indices):
        indices_per_source[i % source_count].append(idx)

    source_id_counter = 1
    for source_indices in indices_per_source:
        if not source_indices:
            continue

        source_title = random.choice(sources_db)
        sources_db.remove(source_title) # Ensure unique sources

        matched_strings = [sentences[i] for i in source_indices]
        match_percentage = (len(matched_strings) / num_sentences) * 100

        # Decide if a match is "Uncited"
        is_uncited = random.choice([True, True, False]) # Higher chance of being uncited

        for i in source_indices:
            # Label with source_id and potential paraphrasing
            is_paraphrased = random.choice([True, False])
            annotated_text_indices[i] = {
                "source_id": source_id_counter,
                "is_uncited": is_uncited,
                "is_paraphrased": is_paraphrased
            }

        matched_sources.append({
            "id": source_id_counter,
            "source_title": source_title,
            "match_percentage": round(match_percentage, 2),
            "matched_strings": matched_strings[:2], # Max 2 strings per source
            "is_uncited": is_uncited,
        })
        source_id_counter += 1

    # Calculate overall similarity and risk score
    similarity_score = round((len(plagiarized_indices) / num_sentences) * 100)
    uncited_sentences = [idx for idx in annotated_text_indices if idx and idx["is_uncited"]]
    plagiarism_risk_score = round((len(uncited_sentences) / num_sentences) * 100)

    return {
        "similarity_score": similarity_score,
        "matched_sources": matched_sources,
        "annotated_text_indices": annotated_text_indices,
        "plagiarism_risk_score": plagiarism_risk_score,
    }

def analyze_ai_writing(text: str) -> dict:
    """
    Simulates an AI writing detection analysis on the given text.

    Args:
        text: The text to analyze.

    Returns:
        A dictionary containing the AI detection results.
    """
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    if not sentences:
        return {
            "ai_score": 0,
            "highlighted_indices": [],
            "rationale": "Not enough content to analyze.",
        }

    num_sentences = len(sentences)
    ai_score = random.randint(0, 100)

    # Determine which sentences to highlight based on the score
    num_to_highlight = math.ceil((ai_score / 100) * num_sentences)
    highlighted_indices = sorted(random.sample(range(num_sentences), k=num_to_highlight))

    # Provide a rationale based on the score
    if ai_score >= 90:
        rationale = "The text exhibits very uniform sentence structures and low perplexity, which are strong indicators of AI generation. It uses common AI phrases and lacks a distinct personal voice."
    elif ai_score >= 60:
        rationale = "Analysis indicates a mix of human and AI-like patterns. Some sentences are uniform and predictable, while others show more natural variation."
    elif ai_score >= 16:
        rationale = "The writing shows some AI characteristics, such as overly formal phrasing in places, but contains enough variation to suggest significant human involvement."
    else:
        rationale = "The text is likely human-written. It demonstrates high perplexity and burstiness, with varied sentence lengths and complex vocabulary, which are typical markers of human writing."

    return {
        "ai_score": ai_score,
        "highlighted_indices": highlighted_indices,
        "rationale": rationale,
    }

def generate_report(text: str, plagiarism_results: dict, ai_results: dict):
    """
    Generates a formatted report from the analysis results.
    """
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]

    # --- REPORT HEADER ---
    plag_score = plagiarism_results["similarity_score"]
    if plag_score <= 15:
        plag_color = "Green"
    elif plag_score <= 40:
        plag_color = "Yellow"
    else:
        plag_color = "Red"

    ai_score = ai_results["ai_score"]
    if ai_score <= 15:
        ai_category = "Likely Human-Written"
    elif ai_score <= 89:
        ai_category = "Mixed Authority"
    else:
        ai_category = "Likely AI-Generated"

    report = "**********************************************\n"
    report += "        DeRok Originality Report\n"
    report += "**********************************************\n\n"
    report += f"Plagiarism Similarity Score: {plag_score}% ({plag_color})\n"
    report += f"AI-Generated Probability Score: {ai_score}% ({ai_category})\n\n"
    report += "--- Annotated Document ---\n"

    # --- ANNOTATED TEXT ---
    annotated_sentences = []
    for i, sentence in enumerate(sentences):
        plag_info = plagiarism_results["annotated_text_indices"][i]
        is_ai = i in ai_results["highlighted_indices"]

        annotated_sentence = sentence
        if is_ai:
            annotated_sentence = f"**_{annotated_sentence}_**"

        if plag_info:
            annotation = f"[{plag_info['source_id']}]"
            if plag_info["is_paraphrased"]:
                annotation += "(Potential Paraphrasing)"
            if plag_info["is_uncited"]:
                annotation += "(Uncited Match)"
            annotated_sentence += f" ({annotation})"

        annotated_sentences.append(annotated_sentence)

    report += " ".join(annotated_sentences) + "\n\n"

    # --- PLAGIARISM ANALYSIS ---
    report += "--- Plagiarism Analysis ---\n"
    report += f"Overall Similarity: {plag_score}%\n"
    report += f"Plagiarism Risk Score (Total Uncited Matches): {plagiarism_results['plagiarism_risk_score']}%\n\n"

    report += "Matched Sources:\n"
    if not plagiarism_results["matched_sources"]:
        report += "No matched sources found.\n"
    else:
        for source in plagiarism_results["matched_sources"]:
            uncited_label = "(Uncited Match)" if source["is_uncited"] else ""
            report += f"{source['id']}. {source['source_title']} {uncited_label}\n"
            report += f"   - Match Percentage: {source['match_percentage']}%\n"
            for s_match in source["matched_strings"]:
                report += f"   - Matched Text: \"{s_match[:80]}...\"\n"
            report += "\n"

    # --- SIDE-BY-SIDE COMPARISON ---
    report += "Side-by-Side Comparison (Top 3 Matches):\n"
    top_sources = plagiarism_results["matched_sources"][:3]
    if not top_sources:
        report += "No sources to compare.\n\n"
    else:
        for source in top_sources:
            report += f"Source {source['id']}: {source['source_title']}\n"
            report += "+-------------------------------------------|-------------------------------------------+\n"
            report += "| Submitted Text                            | Matched Source Text                       |\n"
            report += "+-------------------------------------------|-------------------------------------------+\n"
            # For this simulation, we'll just show the same text.
            for s_match in source["matched_strings"]:
                report += f"| {s_match[:40]:<41} | {s_match[:40]:<41} |\n"
            report += "+-------------------------------------------|-------------------------------------------+\n\n"

    # --- AI DETECTION ANALYSIS ---
    report += "--- AI Writing Detection Analysis ---\n"
    report += f"Overall AI Probability: {ai_score}% ({ai_category})\n\n"
    report += "Rationale & Key Indicators:\n"
    report += f"{ai_results['rationale']}\n\n"

    # --- DISCLAIMER ---
    report += "***DeRok AI Detection Disclaimer:*** *AI detection is not 100% accurate. This tool may produce false positives or negatives. Factors like writing style and editing can impact results. This report should be used as a starting point for review, not as the sole basis for action.*\n"

    return report

if __name__ == "__main__":
    # Sample text for demonstration
    sample_text = (
        "Machine learning is a field of inquiry devoted to understanding and building methods that 'learn' - that is, methods that leverage data to improve performance on some set of tasks. "
        "It is seen as a part of artificial intelligence. Machine learning algorithms build a model based on sample data, known as training data, in order to make predictions or decisions without being explicitly programmed to do so. "
        "These algorithms have dramatically improved the state-of-the-art in many fields. For instance, natural language processing has seen widespread adoption of these techniques. "
        "The core challenge is to generalize from a finite set of examples. Therefore, the system must be able to produce useful outputs for new, unseen inputs. "
        "This ability is crucial for the practical application of any learning model. Ultimately, the goal is to create systems that can learn and adapt on their own. "
        "Future developments will likely focus on more autonomous and robust learning agents that can operate in complex, real-world environments without constant human supervision."
    )

    print("--- Running DeRok AI Assist Analysis ---")

    plagiarism_analysis = analyze_plagiarism(sample_text)
    ai_analysis = analyze_ai_writing(sample_text)

    final_report = generate_report(sample_text, plagiarism_analysis, ai_analysis)

    print(final_report)
