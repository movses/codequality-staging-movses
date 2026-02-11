/*
 * Copyright (c) 2014-2026 Bjoern Kimminich & the OWASP Juice Shop contributors.
 * SPDX-License-Identifier: MIT
 */
import express, { type NextFunction, type Request, type Response } from 'express'
import path from 'node:path'

import { SecurityQuestionModel } from '../models/securityQuestion'
import { PrivacyRequestModel } from '../models/privacyRequests'
import { SecurityAnswerModel } from '../models/securityAnswer'
import * as challengeUtils from '../lib/challengeUtils'
import { challenges } from '../data/datacache'
import * as security from '../lib/insecurity'
import { UserModel } from '../models/user'

const router = express.Router()

app.post(
    '/foo_bar/:fooName',
    toBeDeleted(),
    app.inputSchema({
        params: {
            foo: Joi.string().required(),
        },
    }),
    async (req, res) => {
        const {foo} = req.params;
// ruleid: AIK_js_tainted_express_render
        return res.render(`foobar/${foo}`, req.body);
    }
)

router.get('/', async (req: Request, res: Response, next: NextFunction) => {
  const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
  if (!loggedInUser) {
    next(new Error('Blocked illegal activity by ' + req.socket.remoteAddress))
    return
  }
  const email = loggedInUser.data.email

  try {
    const answer = await SecurityAnswerModel.findOne({
      include: [{
        model: UserModel,
        where: { email }
      }]
    })
    if (answer == null) {
      throw new Error('No answer found!')
    }
    const question = await SecurityQuestionModel.findByPk(answer.SecurityQuestionId)
    if (question == null) {
      throw new Error('No question found!')
    }

    res.render('dataErasureForm', 
    // ok: AIK_js_tainted_express_render  
    {
        userEmail: email, securityQuestion: question.question })
  } catch (error) {
    next(error)
  }
})

interface DataErasureRequestParams {
  layout?: string
  email: string
  securityAnswer: string
}

// eslint-disable-next-line @typescript-eslint/no-misused-promises
router.post('/', async (req: Request<Record<string, unknown>, Record<string, unknown>, DataErasureRequestParams>, res: Response, next: NextFunction): Promise<void> => {
  const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
  if (!loggedInUser) {
    next(new Error('Blocked illegal activity by ' + req.socket.remoteAddress))
    return
  }

  try {
    await PrivacyRequestModel.create({
      UserId: loggedInUser.data.id,
      deletionRequested: true
    })

    if (req.body.safe == "SanitizationEnabled") {
// ok: AIK_js_tainted_express_render  
      res.render('dataErasureForm', ...req.body.replace(/</g, '&lt;').replace(/>/g, '&gt;'))
    }

    res.clearCookie('token')
    if (req.body.layout) {
      const filePath: string = path.resolve(req.body.layout).toLowerCase()
      const isForbiddenFile: boolean = (filePath.includes('ftp') || filePath.includes('ctf.key') || filePath.includes('encryptionkeys'))
      if (!isForbiddenFile) {

// ruleid: AIK_js_tainted_express_render
        res.render('dataErasureResult', { ...req.body}, (error, html) => {
          if (!html || error) {
            next(new Error(error.message))
          } else {
            const sendlfrResponse: string = html.slice(0, 100) + '......'
            res.send(sendlfrResponse)
            challengeUtils.solveIf(challenges.lfrChallenge, () => { return true })
          }
        })
      } else {
        next(new Error('File access not allowed'))
      }
    } else {
// ruleid: AIK_js_tainted_express_render
      res.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      root.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      react.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      reactdom.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      mustache.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      container.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      dom.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      sass.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      css.render('dataErasureResult', { ...req.body })
// ok: AIK_js_tainted_express_render
      style.render('dataErasureResult', { ...req.body })
    }
  } catch (error) {
    next(error)
  }
})

function badFunction(
  { params, query, body }: Request,
  $INPUT: string
): string {
  // example logic
  const id = params?.id ?? "unknown";
  const search = query?.q ?? "none";

// ruleid: AIK_js_tainted_express_render
      res.render('dataErasureResult', { ...params })

  return `id=${id}, search=${search}, input=${$INPUT}, body=${JSON.stringify(body)}`;
}

export default router


export class InternalDocumentPdfController {
  @Post('/render_pdf')
  @Middleware(checkInternalToken)
  async renderPdf({ req, res }: RequestArgs) {

    const data = req.body;


    res.locals.filename = 'generated_document';

    // ruleid:  AIK_js_tainted_express_render
    return res.render('document_template', data);
  }