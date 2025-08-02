from utilities.metadata_lookup import get_employee_metadata
from utilities.embed_store import load_vector_db
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

def generate_offer_letter_for(name: str) -> str:
    metadata = get_employee_metadata(name)
    
    # Load HR policy docs
    leave_db = load_vector_db("leave")
    travel_db = load_vector_db("travel")

    retriever = RetrievalQA.from_chain_type(llm=OpenAI(), retriever=leave_db.as_retriever())
    leave_text = retriever.run(f"What are the leave policies for Band {metadata['Band']}?")
    
    retriever = RetrievalQA.from_chain_type(llm=OpenAI(), retriever=travel_db.as_retriever())
    travel_text = retriever.run(f"What are the travel policies for Band {metadata['Band']}?")
    
    # Final offer letter generation prompt
    prompt = f"""
    Write a formal offer letter for the following employee:

    Name: {metadata['Name']}
    Position: {metadata['Position']}
    Band: {metadata['Band']}
    Team: {metadata['Team']}
    Joining Date: {metadata['Joining Date']}
    Location: {metadata['Location']}

    Salary Breakdown:
    Fixed Salary: ₹{metadata['Fixed Salary']}
    Performance Bonus: ₹{metadata['Performance Bonus']}
    Retention Bonus: ₹{metadata['Retention Bonus']}
    Total CTC: ₹{metadata['Total CTC']}

    Leave Policy:
    {leave_text}

    Travel Policy:
    {travel_text}

    Structure the letter professionally like the sample offer provided earlier.
    """

    llm = OpenAI(temperature=0.3)
    return llm(prompt)
