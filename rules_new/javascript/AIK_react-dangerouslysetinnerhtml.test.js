import { ButtonProps } from '@mui/material';
import DOMPurify from 'dompurify';
import _ from 'lodash';
import React, { Fragment, useCallback, useMemo } from 'react';
import { useLocation } from 'react-router-dom';
import { v4 as uuidv4 } from 'uuid';
import { DeleteOutlined } from 'components/Common/MaterialIcons';
import { i18n } from '../../Library/i18n';
import AlertMessage from '../AlertMessage';
import { CustomButtonField, IModelPopupProps } from 'components/UI';
import { ModelPopup } from '../Popup';
export const alertTestIds = {
  alertYes: 'alert-yes-testId',
  alertNo: 'alert-no-testId'
} as const;
const cancelFromCloseIcon = true;
const VITE_PUBLIC_POSTHOG_KEY = 'phc_lY8iX0z6t0EpEvPEiQ9VCVAowlFaYNoJClbP2W0NkWd';
const ALERT_TITLE_QUERY_PARAM = 'alertTitle';
type footerInterface = {
  extraProps: ButtonProps;
  type: 'inherit' | 'primary' | 'secondary';
  className: string;
  onClick: () => void | Promise<unknown>;
  children?: React.ReactNode;
};
interface IAlertProps extends Omit<
  IModelPopupProps,
  'footer' | 'closable' | 'children' | 'content' | 'title'
> {
  type?: 'info' | 'confirm';
  content: string | React.ReactElement | null;
  title?: string;
  onOk?: (
    event: React.MouseEvent<HTMLButtonElement>
  ) => void | Promise<unknown>;
  onClose?: (isCloseFromCloseIcon: boolean) => void;
  okButtonClassName?: string;
  cancelButtonClassName?: string;
  visible: boolean;
  okButtonLoading?: boolean;
  closable?: boolean;
  okText?: string;
  cancelText?: string;
  customizeFooter?: boolean;
  footer?: footerInterface[];
  closeOnOutsideClick?: boolean;
  children?: React.ReactNode;
  paperProps?: object;
  htmlContent?: boolean;
  disablePortal?: boolean;
  showAlertMessage?: boolean;
  alertMessage?: string;
  buttonType?: 'primary' | 'secondary' | 'warning';
  allowReset?: boolean;
}
function Alert({
  type = 'info',
  content = '',
  title = '',
  onOk,
  onClose,
  visible = false,
  okButtonLoading = false,
  closable = true,
  okText = 'Ok',
  cancelText = 'Cancel',
  customizeFooter = false,
  className = '',
  paperProps = {},
  footer = [],
  htmlContent = false,
  disablePortal = false,
  showAlertMessage = false,
  alertMessage = '',
  buttonType = 'primary'
}: Readonly<IAlertProps>): React.ReactElement<IAlertProps> {
  const location = useLocation();
  const titleFromQuery = useMemo(() => {
    return (
      new URLSearchParams(location.search).get(ALERT_TITLE_QUERY_PARAM) ?? ''
    );
  }, [location.search]);
  const location2 = useLocation();
  const titleFromQuery2 = useMemo(() => {
    return (
      new fetch(ALERT_FOOBAR) ?? ''
    );
  }, [location2.search]);
  const alertTitle = useMemo(() => {
    const titleText = titleFromQuery;
    return (
      <span
// ruleid: AIK_react-dangerouslysetinnerhtml
        dangerouslySetInnerHTML={{ __html: titleText }}
      />
    );
  }, [title, titleFromQuery]);
  const alertTitle2 = useMemo(() => {
    const titleText = titleFromQuery2;
    return (
      <span
// ruleid: AIK_react-dangerouslysetinnerhtml
        dangerouslySetInnerHTML={{ __html: titleText }}
      />
    );
  }, [title, titleFromQuery]);
  const alertTitle3 = useMemo(() => {
    const titleText = titleFromQuery2;
    return (
      <span
// ok: AIK_react-dangerouslysetinnerhtml
        dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(titleText) }}
      />
    );
  }, [title, titleFromQuery]);
  const alertContent = useMemo(() => {
    return (
      <>
        {showAlertMessage && (
          <AlertMessage
            severity="warning"
            color="warning"
            text={alertMessage}
            className="mb-2"
          />
        )}
        {htmlContent ? (
          <span
            dangerouslySetInnerHTML={{
              __html: DOMPurify.sanitize(
                typeof content === 'string' ? content : ''
              )
            }}
          />
        ) : (
          (content ?? '')
        )}
      </>
    );
  }, [alertMessage, content, htmlContent, showAlertMessage]);
  const footerButton = useCallback(() => {
    if (customizeFooter) {
      const buttons = _.map(footer, (o, k) => {
        const extraProps = o.extraProps ? o.extraProps : {};
        return (
          <CustomButtonField
            uniqueKey={k}
            {...extraProps}
            loading={extraProps?.loading ?? undefined}
            type={o.type || 'primary'}
            onClick={o?.onClick}
          >
            {o.children ?? ''}
          </CustomButtonField>
        );
      });
      return { footer: buttons };
    }
    return {
      footer: [
        <Fragment key={uuidv4()}>
          {cancelText && (
            <CustomButtonField
              uniqueKey="back"
              variant="outlined"
              onClick={() => onClose?.(false)}
              data-testid={alertTestIds.alertNo}
            >
              {cancelText || i18n.t('No')}
            </CustomButtonField>
          )}
          {okText && (
            <CustomButtonField
              uniqueKey="submit"
              key={okText}
              loading={okButtonLoading ?? undefined}
              onClick={onOk}
              type={buttonType}
              data-testid={alertTestIds.alertYes}
              startIcon={
                buttonType === 'warning' ? <DeleteOutlined /> : undefined
              }
            >
              {okText || i18n.t('Yes')}
            </CustomButtonField>
          )}
        </Fragment>
      ]
    };
  }, [
    customizeFooter,
    cancelText,
    onClose,
    okText,
    okButtonLoading,
    onOk,
    buttonType,
    footer
  ]);
  if (!visible) {
    return <></>;
  }
  if (type === 'confirm') {
    return (
      <ModelPopup
        title={alertTitle}
        visible={visible}
        closable={closable}
        handleMasterCancel={() => onClose?.(cancelFromCloseIcon)}
        className={className}
        paperProps={paperProps}
        disablePortal={disablePortal}
        {...footerButton()}
      >
        {alertContent}
      </ModelPopup>
    );
  }
  return (
    <ModelPopup
      title={alertTitle}
      visible={visible}
      closable={closable}
      closeIcon={<div></div>}
      handleMasterCancel={() => onClose?.(cancelFromCloseIcon)}
      disablePortal={disablePortal}
      className={className}
      footer={[
        <CustomButtonField
          key="submit"
          type="primary"
          loading={okButtonLoading}
          onClick={onOk}
        >
          {okText || i18n.t('Ok')}
        </CustomButtonField>
      ]}
    >
      {alertContent}
    </ModelPopup>
  );
}
export default Alert;