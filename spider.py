name: Auto Update Subscribe
on:
  schedule:
    - cron: '0 * * * *'
    - cron: '0 0,4,8,12,16,20 * * *'
  workflow_dispatch:

jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4
        with:
          persist-credentials: true

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install requests
        run: pip install requests

      - name: Run script
        run: |
          HOUR=$(date +%H)
          if [ "$GITHUB_EVENT_NAME" = "workflow_dispatch" ]; then
            python spider.py mode=4h
          elif [ "$HOUR" = "0" ] || [ "$HOUR" = "4" ] || [ "$HOUR" = "8" ] || [ "$HOUR" = "12" ] || [ "$HOUR" = "16" ] || [ "$HOUR" = "20" ]; then
            python spider.py mode=4h
          else
            python spider.py mode=1h
          fi

      - name: Commit & Push
        run: |
          git config --global user.name "github-actions"
          git config --global user.email "actions@github.com"
          git add README.md
          git commit -m "auto update $(date '+%Y-%m-%d %H:%M:%S')" || echo "no change"
          git push
