# Contributing Guide

Thank you for your interest in contributing to the News Aggregator project! This guide will help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone <your-fork-url>`
3. Create a branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Commit: `git commit -m "Add your feature"`
6. Push: `git push origin feature/your-feature-name`
7. Open a Pull Request

## Development Setup

See [SETUP_GUIDE.md](./SETUP_GUIDE.md) for detailed setup instructions.

## Code Style

### Python (Backend)
- Follow PEP 8 style guide
- Use `black` for formatting
- Use `isort` for import sorting
- Maximum line length: 100 characters

```bash
black .
isort .
```

### TypeScript/JavaScript (Frontend)
- Follow ESLint rules
- Use Prettier for formatting
- Use TypeScript for type safety

```bash
npm run lint
npm run format
```

## Commit Messages

Follow conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Maintenance tasks

Example:
```
feat: add article summarization endpoint
fix: resolve database connection timeout
docs: update API documentation
```

## Testing

### Backend Tests
```bash
cd backend
pytest
pytest --cov=. --cov-report=html
```

### Frontend Tests
```bash
cd frontend
npm test
npm run test:e2e
```

### Test Coverage
- Aim for >80% code coverage
- Write tests for new features
- Update tests when fixing bugs

## Pull Request Process

1. **Update Documentation**: Update relevant docs if needed
2. **Add Tests**: Ensure new code is tested
3. **Update CHANGELOG**: Add entry for your changes
4. **Check CI**: Ensure all CI checks pass
5. **Request Review**: Request review from maintainers

### PR Checklist
- [ ] Code follows style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
- [ ] CI checks pass

## Code Review Guidelines

### For Authors
- Keep PRs focused and small
- Provide clear description
- Respond to feedback promptly
- Update PR based on feedback

### For Reviewers
- Be constructive and respectful
- Focus on code, not person
- Suggest improvements clearly
- Approve when satisfied

## Project Structure

```
news-aggregator/
├── frontend/          # Next.js frontend
├── backend/           # FastAPI backend services
├── infrastructure/    # K8s, Docker configs
├── docs/             # Documentation
├── tests/            # E2E tests
└── shared/           # Shared code/types
```

## Feature Development

### Adding a New Feature

1. **Design**: Document the feature design
2. **API**: Design API endpoints (if needed)
3. **Database**: Update schema if needed
4. **Implementation**: Write code
5. **Tests**: Write tests
6. **Documentation**: Update docs

### Adding a New Service

1. Create service directory in `backend/`
2. Add Dockerfile
3. Update `docker-compose.yml`
4. Add Kubernetes manifests
5. Update API Gateway config
6. Document in `ARCHITECTURE.md`

## Bug Reports

When reporting bugs, include:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, versions)
- Screenshots (if applicable)

## Feature Requests

When requesting features:
- Describe the feature clearly
- Explain the use case
- Suggest implementation approach (optional)
- Consider alternatives

## Questions?

- Open an issue for questions
- Check existing documentation
- Review existing code

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Respect different viewpoints

Thank you for contributing! 🎉

