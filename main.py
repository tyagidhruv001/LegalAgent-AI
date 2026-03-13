from agent.classifier import classify_query
from agent.retriever import retrieve
from agent.analyzer import analyze_legal_text
from agent.responder import generate_answer

def run_agent(query):

    trace = []

    # Step 1: classify query
    task = classify_query(query)
    trace.append(f"Step 1: Query classified as {task.upper()}")

    # Step 2: retrieve documents
    docs = retrieve(query)
    trace.append(f"Step 2: Retrieved {len(docs)} legal chunks")

    # Step 3: analyze legal text
    context = analyze_legal_text(docs)
    trace.append("Step 3: Analyzed legal context")

    # Step 4: generate response
    answer = generate_answer(query, context, task)
    trace.append("Step 4: Generated final response")

    return task, answer, trace, docs


if __name__ == "__main__":

    q = input("Ask a legal question: ")

    mode, answer, trace, docs = run_agent(q)

    print("\nAgent Reasoning Trace")
    print("---------------------")

    for step in trace:
        print(step)

    print("\nMode:", mode.upper())

    print("\nAnswer:\n")
    print(answer)

    print("\nSource Cases:")
    for d in docs:
        print("-", d["source"])