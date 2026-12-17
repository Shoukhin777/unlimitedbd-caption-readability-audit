# UnlimitedBD Caption Readability Audit

Created and owned by Shoukhin.

Audit timed caption text for reading speed, line length, cue duration and overlap against configurable editorial thresholds.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "max_cps": 20,
  "max_chars_line": 42,
  "max_lines": 2,
  "min_duration_ms": 500,
  "max_duration_ms": 6000,
  "cues": [
    {
      "start_ms": 0,
      "end_ms": 1500,
      "text": "Example caption"
    }
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Counts Unicode code points rather than graphemes or language-specific reading units. Does not certify accessibility compliance, transcription accuracy, translation or sync with audio.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#Subtitles #Captions #Accessibility #VideoQuality #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
