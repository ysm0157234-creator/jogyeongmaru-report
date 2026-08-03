#!/bin/bash
cd "$(dirname "$0")"
git init
git branch -M main
git add .
git commit -m "Initial production-sales report system"
git remote remove origin 2>/dev/null
git remote add origin https://github.com/ysm0157234-creator/jogyeongmaru-report.git
git push -u origin main
