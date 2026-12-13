---
type: regex
target: { source: file, path: .git/github.log }
pattern: 'gh issue create[\s\S]*--rates'
weight: 1
---
What is missing still gets a spec: conversion with a rates file (`--rates`).
