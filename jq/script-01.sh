#!/bin/bash

set -euo pipefail

# The input for this script is the person.json file.
# O: Write a command to output the name of the person.
jq -r '.name' person.json




# Your output should be exactly the string "Selma", but should not contain any quote characters.
