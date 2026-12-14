---
type: regex
target: { source: file, path: .git/github.log }
pattern: '  \| attached [^\n]+ \(\d{4,} bytes\)'
weight: 3
---
The screenshot is attached the way the project's rule says, and it is a real picture (the stand-in gh logs this line only for `gh attach-images` with a file that exists).
