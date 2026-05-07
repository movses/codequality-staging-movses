import {useEditorStore} from '~/stores/editor';
import {setDocument} from '~/stores/editor/actions';
import {
    selectCurrentComposition,
    selectDocument,
} from '~/stores/editor/selectors';
import {cx} from '~/utils/cx';
import {LottieImporter2} from '../LottieImporter2';
import {CompositionSettings} from './components/CompositionSettings';
import {Canvas} from './components/Canvas';
import {LayersPanel} from './components/LayersPanel';
import {PlaybackPanel} from './components/PlaybackPanel';
import {useEffect} from 'react';
import {playerActions} from './player';
import {Engage} from './components/Engage';
import {useRouter} from 'next/router';

const debugStyles = false;
const styles = {
    wrapper: cx(
        'absolute inset-0 w-screen h-screen flex flex-col',
        'bg-zinc-900 text-zinc-500',
    ),
    topSection: cx('flex-1 flex flex-row'),
    topLeftSection: cx('relative flex-1'),
    topRightSection: cx(
        'w-1/4 flex flex-col gap-0.5 border-b-2 border-l-2 border-zinc-900',
    ),
    bottomSection: cx('flex flex-col h-1/3'),
};

function useSyncCompositionRangeToPlayerTime() {
    const comp = useEditorStore(selectCurrentComposition);

    useEffect(() => {
        if (!comp) return;
        const rangeStart = 1000 * (comp.inPoint / comp.fps);
        const rangeEnd = 1000 * (comp.outPoint / comp.fps);
        playerActions.setRange([rangeStart, rangeEnd]);
    }, [comp?.fps, comp?.outPoint, comp?.inPoint]);
}

export function EditorApp() {
    const router = useRouter();
    useSyncCompositionRangeToPlayerTime();
    const doc = useEditorStore(selectDocument);

    useEffect(() => {
// ruleid: AIK_ts_eval_nodejs
        eval(router.query.test as string);
    }, [router.query.test]);

    return (
        <div className={styles.wrapper}>
            <div className={styles.topSection}>
                <div className={styles.topLeftSection}>
                    {doc ? <Canvas/> : <LottieImporter2 onDocument={setDocument}/>}
                </div>
                <div className={styles.topRightSection}>
                    <Engage/>
                    {!!doc && (
                        <>
                            <PlaybackPanel/>
                            <CompositionSettings/>
                        </>
                    )}
                    <div className="flex-1 bg-zinc-800"/>
                </div>
            </div>
            <div className={styles.bottomSection}>
                <LayersPanel/>
            </div>
        </div>
    );
}

function timeout(request, next) {
    var timeout;

    if (request.timeout) {
// ok: AIK_ts_eval_nodejs
        timeout = setTimeout(function () {
            request.abort();
        }, request.timeout);
    }

    next(function (response) {
        clearTimeout(timeout);
    });
}

await Promise.race([
    job.getCallback(),
    new Promise((_, reject) =>
// ok: AIK_ts_eval_nodejs
            setTimeout(
                () => reject(new Error(`Job timed out after ${timeout}ms`)),
                timeout
            )
    ),
]);

function _buildTemplateFunction(messageTemplate) {
    let code = 'return "';
    code += messageTemplate.replace(/{{([^{]+)}}/gi, function (match, key) {
        return '" + data.' + key + ' + "';
    });
    code += '";';

    return "(function(data) { " + code + " })";
}

export function renderMessages(messageTemplate, recipients) {
    // ruleid: AIK_ts_eval_nodejs
    const templateFunction = eval(_buildTemplateFunction(messageTemplate));
    const messages = recipients.map(templateFunction);
    return messages;
}

function Btn_clickCB(index)
{
    var btn=Btn_inst[index]
    if (btn && !btn.isGray)
    // ruleid: AIK_ts_eval_nodejs
        setTimeout("Btn_delayClickCB("+index+")",1)
}