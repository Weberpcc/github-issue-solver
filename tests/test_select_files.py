from app.llm_service import select_relevant_files

files = [
    "README.md",
    "package.json",
    "src/App.jsx",
    "src/context/ThemeContext.js",
    "src/components/Navbar.jsx",
    "src/components/ThemeToggle.jsx",
    "src/styles/theme.css",
    "Dockerfile",
]

result = select_relevant_files(
    issue_title="Dark mode toggle is slow",
    issue_body="Switching between dark mode and light mode freezes the UI.",
    repository_files=files,
)

print("\nRelevant Files:")
for file in result:
    print(file)