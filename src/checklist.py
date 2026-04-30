"""Estate-planning checklist + per-state document list.

⚠️ NOT legal advice. Output is a checklist for working with an attorney.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Document:
    name: str
    description: str
    required_witnesses: int
    notarization_required: bool
    state_specific_notes: str = ""


# Common documents (all states)
CORE_DOCS: list[Document] = [
    Document("Last Will and Testament", "Directs distribution of probate assets, names executor, names guardian for minors.", 2, False,
             "Some states (LA, ME, NC) require notarization for self-proving affidavit."),
    Document("Durable Financial Power of Attorney", "Authorizes someone to handle finances if you're incapacitated.", 0, True),
    Document("Healthcare Power of Attorney / Healthcare Proxy",
             "Authorizes a healthcare agent to make medical decisions.", 2, True,
             "Some states use combined 'advance directive' form."),
    Document("Living Will / Advance Directive", "Documents your end-of-life care preferences.", 2, True),
    Document("HIPAA Release", "Allows your agent + family to access medical records.", 0, False),
]

# Optional / commonly recommended
OPTIONAL_DOCS: list[Document] = [
    Document("Revocable Living Trust", "Funded trust avoids probate, manages assets if incapacitated.", 0, True,
             "Most useful in states with slow/expensive probate (CA, FL, NY)."),
    Document("Letter of Instruction", "Non-legal document with passwords, account info, funeral wishes.", 0, False),
    Document("Beneficiary Designations Update",
             "Update 401k/IRA/life insurance beneficiaries directly with the institution.", 0, False),
    Document("Digital Asset Inventory + Access Plan",
             "List of online accounts + how heirs can access them.", 0, False),
]

# State-specific extras
STATE_DOCS: dict[str, list[Document]] = {
    "California": [
        Document("California Probate Code §6240 Will (Statutory Will)",
                 "California offers a simplified statutory will form for small estates.", 2, False),
    ],
    "Florida": [
        Document("Designation of Health Care Surrogate",
                 "Florida-specific healthcare proxy form (alternative to general HC POA).", 2, False),
    ],
    "Texas": [
        Document("Texas Statutory Durable Power of Attorney",
                 "Texas Estates Code §752 statutory POA form.", 0, True),
    ],
}


def checklist_for(*, state: str, has_minor_children: bool, has_business_interests: bool,
                   has_real_estate_in_multiple_states: bool, estate_value_usd: int) -> list[Document]:
    docs: list[Document] = list(CORE_DOCS)

    # Always recommend the optional ones
    docs.extend(OPTIONAL_DOCS)

    # Add state extras
    docs.extend(STATE_DOCS.get(state, []))

    return docs


CONTEXT_FLAGS_PROMPTS = [
    "Have you reviewed the beneficiary designations on each retirement account / life-insurance policy in the last 2 years?",
    "Do you have a will that was prepared in your CURRENT state of residence?",
    "If you have minor children, have you named a guardian (and a backup) in your will?",
    "Do you have copies of your documents stored in 2 places (e.g., home safe + attorney's office)?",
    "Have you told your executor where to find these documents?",
]
