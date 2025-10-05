# Contributing to Movies vs Books

Thank you for your interest in contributing to this project! 

## How to Contribute

### Reporting Bugs
- Open an issue describing the bug
- Include steps to reproduce
- Mention your Python version and OS

### Suggesting Enhancements
- Open an issue with your suggestion
- Explain the use case and benefits
- Consider submitting a pull request!

### Adding More Movie Adaptations

The easiest way to contribute is by adding more movie-to-book adaptations to the sample list:

1. Fork the repository
2. Edit `main.py` and add entries to `SAMPLE_ADAPTATIONS`:
   ```python
   ("Movie Title", Year, "Book Title", "Author Name"),
   ```
3. Test that your additions work
4. Submit a pull request

### Code Contributions

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test your changes
5. Commit your changes (`git commit -m 'Add some amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Code Style

- Follow PEP 8 guidelines
- Add docstrings to functions
- Keep functions focused and modular
- Add comments for complex logic

## Testing

Before submitting a PR:
- Test with the sample dataset
- Ensure all API calls work
- Verify CSV export works correctly

## Questions?

Feel free to open an issue for any questions or discussions!
