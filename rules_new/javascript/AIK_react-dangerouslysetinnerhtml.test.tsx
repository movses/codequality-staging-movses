import DOMPurify from "dompurify"
import sanitize from "xss"

function TestComponent1() {
    // ok:AIK_react-dangerouslysetinnerhtml
  return <div dangerouslySetInnerHTML={createMarkup()} />;
}

function TestComponent2(foo) {
    // ruleid:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: foo.bar},a:b};
    return React.createElement('div', params);
}

function TestComponent2(foo) {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: parseInt(foo.bar)},a:b};
    return React.createElement('div', params);
}

function TestComponent2(foo) {
    // ruleid:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: sanitaaizeHtml(foo.bar)},a:b};
    return React.createElement('div', params);
}
function TestComponent2(foo) {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: htmlEscape(foo.bar)},a:b};
    return React.createElement('div', params);
}
function TestComponent2(foo) {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: sanitizeHtml(foo.bar)},a:b};
    return React.createElement('div', params);
}
function TestComponent2(foo) {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: attrEscape(foo.bar)},a:b};
    return React.createElement('div', params);
}

{collaborationSectionData.paragraphs.map((item, i) => (
  <li key={`collaboration-p-${i}`} dangerouslySetInnerHTML={{
// todook:AIK_react-dangerouslysetinnerhtml
    __html: item,}}>
  </li>
))}

function TestComponent3() {
    // ok:AIK_react-dangerouslysetinnerhtml
  return <li className={"foobar"} dangerouslySetInnerHTML={{__html: params}} />;
}


function OkComponent1() {
    // ok:AIK_react-dangerouslysetinnerhtml
  return <li className={"foobar"} dangerouslySetInnerHTML={{__html: DOMPurify.sanitize(foo)}} />;
}



function OkComponent2() {
    // ok:AIK_react-dangerouslysetinnerhtml
  return <li className={"foobar"} dangerouslySetInnerHTML={DOMPurify.sanitize(createMarkup())} />;
}

function OkComponent3() {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: sanitize(foo)},a:b};
    return React.createElement('div', params);
}

function OkComponent4() {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: 'test123', dangerouslySetInnerHTML: {__html: "hi"},a:b};
    return React.createElement('div', params);
}

function OkComponent5() {
    // ok:AIK_react-dangerouslysetinnerhtml
  return <li class="foobar" selected={true} />;
}

function OkComponent6() {
    // ok:AIK_react-dangerouslysetinnerhtml
    let params = {smth: "test123", style: {color: 'red'}};
    return React.createElement('div', params);
}
export const ErrorDetails = ({
  error,
  path,
}: {
  error: TestError;
  path: string;
}) => (
  <Container
    dangerouslySetInnerHTML={{
    // ruleid:AIK_react-dangerouslysetinnerhtml
        __html: formatDiffMessage(error, path)
    }} ></Container>)

export const ExternalMediaFileEmbed = TiptapNode.create({
  name: "mediaEmbed",
  selectable: false,
  draggable: true,
  atom: true,
  group: "block",
  addAttributes: () => ({
    html: { default: null },
    url: { default: null },
    title: { default: null },
  }),
  parseHTML: () => [{ tag: "media-embed" }],
  renderHTML: ({ HTMLAttributes }) => ["media-embed", HTMLAttributes],
  addNodeView() {
    return ReactNodeViewRenderer(
      ({ editor, node, deleteNode }: NodeViewProps) => (
        <NodeViewWrapper>
          <div className="embed">
            <div
              className="preview"
              dangerouslySetInnerHTML={{
// ruleid:AIK_react-dangerouslysetinnerhtml
                 __html: cast(node.attrs.html) }}
            ></div>
            <div className="content">
              <Icon name="file-earmark-play-fill" className="type-icon" />
              <div>
                <h4 className="text-singleline">{node.attrs.title}</h4>
                {node.attrs.url ? (
                  <div className="text-singleline">
                    <a
                      href={cast(node.attrs.url)}
                      target="_blank"
                      rel="noreferrer"
                    >
                      {node.attrs.url}
                    </a>
                  </div>
                ) : null}
              </div>
            </div>
            {editor.isEditable ? (
              <div className="actions">
                <Button
                  color="danger"
                  outline
                  aria-label="Remove"
                  onClick={deleteNode}
                >
                  <Icon name="trash2" />
                </Button>
              </div>
            ) : null}
          </div>
        </NodeViewWrapper>
      )
    );
  },
  addCommands() {
    return {
      insertMediaEmbed: createInsertCommand("mediaEmbed"),
    };
  },
});