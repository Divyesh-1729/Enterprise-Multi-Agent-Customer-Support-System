from pathlib import Path

ROOT=Path.cwd()

DIRECTORIES=[
    "app",
    "app/agents",
    "app/services",
    "app/static",
    "app/templates",
    "data",  #For sample starting data
    "rails",  #For guardrails
]


FILES=[
    ".env",
    "app/agents/workflow.py",
    "app/config.py",
    "app/db.py",
    "app/main.py",
    "app/services/aws_client.py",
    "app/services/facts.py",
    "app/services/guardrails.py",
    "app/services/llm.py",
    "app/services/memory.py",
    "app/static/app.js",
    "app/static/style.css",
    "app/templates/index.html",
    "app/__init__.py",
    "data/orders.json",
    "data/policies.json",
    "docs/Enterprise Multi-Agent Support Architecture.png",
    "docs/Enterprise_Multi_Agent_Customer_Support_Doc.md",
    "docs/Enterprise_Multi_Agent_Implementation_Order.md",
    "rails/rails.co",
    "README.md",
    "requirements.txt",
    "scripts/create_test_order.py",
    "tests/test_routing.py",
]

def main():
    created_dirs=0
    created_files=0
    existing_files=0

    for relative_dir in DIRECTORIES:
        folder=ROOT/relative_dir
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created_dirs+=1

    for relative_file in FILES:
        file_path=ROOT/relative_file
        file_path.parent.mkdir(parents=True, exist_ok=True)

        if file_path.exists():
            existing_files+=1
            continue

        file_path.touch()
        created_files+=1

    print("\nProject structure created successfully!")



if __name__=="__main__":
    main()