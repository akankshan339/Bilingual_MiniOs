#!/bin/sh
echo "कृपया हटाने के लिए फ़ाइल या फोल्डर का नाम दर्ज करें:"
read filename
rm -r "$filename"
echo "$filename हटा दिया गया है।"
