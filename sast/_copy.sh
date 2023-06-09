# Copy SAST files from other repo
# ./_copy.sh ../../sast-tool/
cp $1/index.js .
cp $1/package.json .
cp $1/package-lock.json .

rm -R source/
cp -R $1/source/ .

rm -R rules/
cp -R $1/rules/ .
