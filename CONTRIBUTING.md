# Contributing to Business-Success-and-Failure-Rate-Calculator

Thank you for your interest in contributing to **Business-Success-and-Failure-Rate-Calculator**! This document outlines our contribution guidelines, code standards, development setup, and pull request workflows.

---

## 📜 Code of Conduct

We are committed to providing an open, welcoming, and inclusive environment. All contributors and maintainers are expected to adhere to our [Code of Conduct](CODE_OF_CONDUCT.md).

---

## 🚀 Getting Started

### Prerequisites
- **Python**: 3.11 or higher
- **Node.js**: 20.x or higher
- **Docker**: Optional, for container testing

### Setting Up Development Environment

```bash
# 1. Clone repository
git clone https://github.com/Business-Success-and-Failure-Rate-Calculator/Business-Success-and-Failure-Rate-Calculator.git
cd Business-Success-and-Failure-Rate-Calculator

# 2. Setup Python virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt

# 3. Setup Frontend Node modules
cd frontend
npm install
cd ..
```

---

## 🧪 Testing Guidelines

Before submitting any code changes, ensure all backend unit tests and frontend builds pass cleanly:

### Backend PyTest Suite
```bash
# Run pytest with PYTHONPATH set
PYTHONPATH=. .venv/bin/python -m pytest backend/tests/
```

### Frontend Build & Type Validation
```bash
cd frontend
npm run lint
npm run build
```

---

## 📂 Code Style & Formatting

- **Python**: Follow PEP 8 guidelines. Use type hints for function arguments and return signatures.
- **TypeScript / React**: Use functional components, strict TypeScript interfaces, and Tailwind CSS classes.
- **Documentation**: All public functions and mathematical modules (`actuarial.py`, `monte_carlo.py`, `sensitivity.py`) must include clear docstrings.

---

## 🔄 Pull Request (PR) Process

1. **Fork & Branch**: Create a feature branch off `main` (e.g., `feature/add-weibull-smoothing` or `fix/monte-carlo-variance`).
2. **Commit Messages**: Use concise, imperative commit messages (e.g., `feat(engine): add 2-parameter Weibull curve fitting`).
3. **Tests**: Add unit tests in `backend/tests/` for new core features or bug fixes.
4. **Documentation**: Update relevant `.md` files if adding new REST API endpoints or data sources.
5. **Open PR**: Submit a pull request against `main` detailing the motivation, changes made, and verification steps.

---

## 💬 Community & Questions

If you have questions, bug reports, or feature requests, please open an issue on GitHub.
