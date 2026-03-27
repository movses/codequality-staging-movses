require("dotenv/config");
const express = require("express");

const path = require('node:path');

const app = express();

app.get('/file/:name', async function (req, res, next) {
  var options = {
    root: path.join(__dirname, req.query.path),
    dotfiles: 'deny',
    headers: {
      'x-timestamp': Date.now(),
      'x-sent': true
    }
  }

  var fileName = req.params.name
  // ruleid: AIK_js-path-traversal-sendFile
  const x = await res.sendFile(fileName, function (err) {
    if (err) {
      console.log(err)
      next(err)
    } else {
      console.log('Sent:', fileName, options)
    }
  })
})

app.get('/file/:name', async function (req, res, next) {
  var safeOptions = {
    root: path.join(__dirname, '/public'),
    dotfiles: 'deny',
    headers: {
      'x-timestamp': Date.now(),
      'x-sent': true
    }
  }

  var fileName = req.params.name
  // ok: AIK_js-path-traversal-sendFile
  const x = await res.sendFile(fileName, safeOptions, function (err) {
    if (err) {
      console.log(err)
      next(err)
    } else {
      console.log('Sent:', fileName, options)
    }
  })
})

app.get('/user/:uid/photos/:file', function (req, res) {
  var uid = req.params.uid
  var file = req.params.file

  req.user.mayViewFilesFrom(uid, function (yes) {
    if (yes) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile('/uploads/' + uid + '/' + file)
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var file = req.params.file

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile(file)
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var interpolatedFile = req.params.file

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile(`${interpolatedFile}`)
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var interpolatedFile = `${req.params.file}`

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile(interpolatedFile)
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var file = req.params.file

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ok: AIK_js-path-traversal-sendFile
      res.sendFile(file, { root: "/public",
      dotfiles: 'deny',
      headers: {
      'x-timestamp': Date.now(),
      'x-sent': true
        } 
      })
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

function serveKeyFiles () {
  return ({ params }: Request, res: Response, next: NextFunction) => {
    const file = params.file

    if (!file.includes('/')) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile(path.resolve('encryptionkeys/', file))
    } else {
      res.status(403)
      next(new Error('File names cannot contain forward slashes!'))
    }
  }
}
app.get('/photos/:file', function (req, res) {
  var file = req.params.file

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ok: AIK_js-path-traversal-sendFile
      res.sendFile(file, {
      dotfiles: 'ignore',
      root: path.join(__dirname, '/public'),
      headers: {
      'x-timestamp': Date.now(),
      'x-sent': true
        } 
      })
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var file = req.params.file
  var filePath = req.params.path

  req.user.mayViewFilesFrom(() => {
    if (file) {
    // ruleid: AIK_js-path-traversal-sendFile
      res.sendFile("/public", {
      dotfiles: 'ignore',
      root: filePath + file,
      headers: {
      'x-timestamp': Date.now(),
      'x-sent': true
        } 
      })
    } else {
      res.status(403).send("Sorry! You can't see that.")
    }
  })
})

app.get('/photos/:file', function (req, res) {
  var interpolatedFile = `${req.params.file}`

  req.user.mayViewFilesFrom(() => {
    if (!file.includes('/')) {
      // ok: AIK_js-path-traversal-sendFile
      res.sendFile(path.resolve('logs/', file))
    }
  })
})


app.listen(8080);

module.exports = app;
