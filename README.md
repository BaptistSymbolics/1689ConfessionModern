# 1689 Baptist Confession of Faith (Modern Language)

> **Beta (v0.9.0)** — This edition is under active review. Text and prooftexts may change before the 1.0 release. Feedback and corrections are welcome via [GitHub Issues](https://github.com/BaptistSymbolics/1689ConfessionModern/issues).

## Downloads

[Versioned releases can be found here.](https://github.com/BaptistSymbolics/1689ConfessionModern/releases)

## Project Overview

This project provides a modernized-language edition of the 1689 Baptist Confession of Faith (Second London Baptist Confession). Our goal is to provide a publicly accessible, freely distributable version that preserves the theological content while updating archaic language for contemporary readers.

For the original-language edition, see [1689Confession](https://github.com/BaptistSymbolics/1689Confession).

## Background

The Second London Baptist Confession of Faith was first published in 1677 and formally adopted by Particular Baptist churches meeting in London in 1689. It is closely based on the Westminster Confession of Faith (1646), modified to reflect Baptist convictions regarding believer's baptism, congregational church government, and religious liberty.

### This Edition

This edition is a conservative modernization of the confession text:
- Archaic verb forms updated (hath/doth/maketh to has/does/makes)
- Archaic relative pronouns modernized (whereby to by which, wherein to in which)
- 32 chapters, 160 paragraphs
- Verse references use full book names
- All original content preserved; no theological content removed

## Features

- Structured data maintained in TOML format
- Version-controlled document history
- Publicly accessible PDF generation
- Open collaboration model
- Creative Commons licensed
- Modernized language with scholarly fidelity

## TOML Structure

Each paragraph is a separate TOML file in `src/`. The format uses `[[sections]]` blocks to create numbered footnotes:

```toml
chapter = "1"
chapter_title = "Of the Holy Scriptures"
paragraph = "1"

[[sections]]
text = "The Holy Scripture is the only sufficient, certain, and infallible"
verses = ""
[[sections]]
text = "rule of all saving Knowledge, Faith and Obedience;"
verses = "2 Timothy 3:15,16,17; Isaiah 8:20"
```

Sections concatenate with spaces at render time. Each section's `verses` field becomes a footnote.

## License

This project is released under the Creative Commons Zero v1.0 Universal (CC0-1.0) license.

[![License: CC0-1.0](https://licensebuttons.net/l/zero/1.0/80x15.png)](http://creativecommons.org/publicdomain/zero/1.0/)

You are free to:
- Use the document for any purpose
- Modify and distribute the work
- Use commercially or non-commercially

## Contributing

Contributions are welcome! Please open an issue or submit a pull request with your suggestions.

## Contact

For questions, suggestions, or discussions, please open an issue in the GitHub repository.
