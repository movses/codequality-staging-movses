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



// ok:AIK_react-dangerouslysetinnerhtml
{collaborationSectionData.paragraphs.map((item, i) => (
  <li key={`collaboration-p-${i}`} dangerouslySetInnerHTML={{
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