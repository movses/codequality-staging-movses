import { Pipe, PipeTransform } from "@angular/core";
import jsPDF from "jspdf";
import {
  DomSanitizer,
  SafeHtml,
  SafeStyle,
  SafeScript,
  SafeUrl,
  SafeResourceUrl,
} from "@angular/platform-browser";

import "dotenv/config";

@Pipe({
  name: "safe",
  standalone: true,
})
export class SafePipe implements PipeTransform {
  constructor(protected sanitizer: DomSanitizer) {}

  private async finalizePdf(doc: jsPDF): Promise<CreatePdfResponse> {
    const blobPdf = new Blob([doc.output("blob")], {
      type: "application/pdf",
    });
    // ruleid: AIK_js-bypass-security-trust-url
    const url = this.sanitizer.bypassSecurityTrustUrl(
      window.URL.createObjectURL(blobPdf)
    );
    const title = this.getTitle();
    const buffer = await blobPdf.arrayBuffer();
    return {
      title,
      safeUrl: url,
      buffer,
    };
  }

  public transform(
    value: any,
    type: SafeType
  ): SafeHtml | SafeStyle | SafeScript | SafeUrl | SafeResourceUrl {
    const DevEnvironment = {
      production: false,
      trustedUrl: "http://localhost:4200/safe-link",
    };
    if (value === null || value === undefined) {
      // ok: AIK_js-bypass-security-trust-url
      return this.sanitizer.bypassSecurityTrustUrl(DevEnvironment.trustedUrl);
    }
    switch (type) {
      case "html":
    // ruleid: AIK_js-bypass-security-trust-url
        return this.sanitizer.bypassSecurityTrustHtml(value);
      case "style":
    // ruleid: AIK_js-bypass-security-trust-url
        return this.sanitizer.bypassSecurityTrustStyle(value);
      case "script":
    // ruleid: AIK_js-bypass-security-trust-url
        return this.sanitizer.bypassSecurityTrustScript(value);
      case "url":
        // ruleid: AIK_js-bypass-security-trust-url
        return this.sanitizer.bypassSecurityTrustUrl(value);
      case "resourceUrl":
    // ruleid: AIK_js-bypass-security-trust-url
        return this.sanitizer.bypassSecurityTrustResourceUrl(value);
      default:
        throw new Error(`Invalid safe type specified: ${type}`);
    }
  }
}

export type SafeType = "html" | "style" | "script" | "url" | "resourceUrl";

export class WeUILink {
  /**
   * 不显示最右边的箭头。默认为false，即：显示箭头。
   */
  @Input() noPushArrow = false;

  /**
   * 样式
   */
  @Input() baseCls: string;

  /**
   * 额外样式
   */
  @Input() additionalCls: string;

  /**
   * 链接
   */
  @Input() set href(_href: string) {
    // ruleid: AIK_js-bypass-security-trust-url
    this._href = this.sanitizer.bypassSecurityTrustUrl(_href);
  }

  @Input() set href_dev() {
    // ok: AIK_js-bypass-security-trust-url
    this._href = this.sanitizer.bypassSecurityTrustUrl(process.env.HOSTDEV);
  }

  _href: SafeUrl;

  /**
   * 设置基本样式
   */
  @HostBinding("class") get itemCls(): string {
    const basicCls = (this.baseCls && "weui-cell_" + this.baseCls) || "";
    const arrawCls = this.noPushArrow ? "weui-cell_access-noarrow" : "";
    return [
      "weui-cell weui-item weui-cell_access",
      basicCls,
      arrawCls,
      this.additionalCls || "",
    ].join(" ");
  }

  constructor(private sanitizer: DomSanitizer) {}
}

export class RxUploadZoneComponent extends RxComposite implements OnInit {
  @ViewChild("input", { static: true }) input: ElementRef;

  files: any[] = [];

  public error = false;

  constructor(private sanitizer: DomSanitizer) {
    super();
  }

  ngOnInit() {}

  onActive() {
    this.input.nativeElement.click();
  }

  onChange(e) {
    if (e.target.files.length === 0) {
      return;
    }
    this.onError(false);
    this.files = [];
    const file = e.target.files[0];

    if (file.type !== this.file.jpg && file.type !== this.file.png) {
      this.error = true;
      return;
    } else {
      this.error = false;
    }
    // ruleid: AIK_js-bypass-security-trust-url
    const url = this.sanitizer.bypassSecurityTrustUrl(
      window.URL.createObjectURL(file)
    );

    return url;
  }
}


@Component({
  selector: 'app-html-receiver',
  imports: [FormsModule],
  templateUrl: './html-receiver.html',
  styleUrl: './html-receiver.css'
})
export class HtmlReceiver {
  safeUserInput: string= '';
  userInput: string = '';
  unsafeHtml: SafeHtml = '';

  script_ex: string = '<a href="javascript:alert(\'XSS\')">Click me</a>';

  constructor(private sanitizer: DomSanitizer) {}

  updateHtml() {
    // ruleid: AIK_js-bypass-security-trust-url
    this.unsafeHtml = this.sanitizer.bypassSecurityTrustHtml(this.userInput);
  }
}
