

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