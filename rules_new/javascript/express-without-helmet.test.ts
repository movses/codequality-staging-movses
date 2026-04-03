import express from "express";

const create_without_import(): ILivenessHttpServer => {
    return new LivenessHttpServer(
      new DateService(),
      // ruleid: AIK_express-without-helmet
      express(),
      LoggerFactory.createLogger(123456789)
    );
  }

import { isDefined, Nullable } from "@nowjobs/shared";
import { Server } from "node:http";
import { isString } from "../../lib/typeguards/index.js";
import { DateService, IDateService } from "../DateService.js";
import { ILivenessHttpServer } from "./types.js";
import { ILogger, LoggerFactory } from "../logging/index.js";
import helmet from "helmet";
/**
 * A simple http server that can be used to check the health of the message consumer.
 * You can ping it with /healthz?timeout=<ms> to check if the consumer has been active in the last <ms> milliseconds.
 * - Timeout will default to 10000ms.
 * - Port will default to 8888
 */
export class LivenessHttpServer implements ILivenessHttpServer {
  private server: Server | undefined;
  private lastActivity: Nullable<number> = null;
  public constructor(
    private readonly dateService: IDateService,
    private readonly express: express.Express,
    private readonly logger: ILogger
  ) {}
  public static create(): ILivenessHttpServer {
    return new LivenessHttpServer(
      new DateService(),
      // ok: AIK_express-without-helmet
      express(),
      LoggerFactory.createLogger(123456789)
    );
  }
  public start(port: number = 8888): void {
    this.logger.info("Starting liveness http server..");
    this.ping(this.dateService.getNow().getTime());
    this.express.use(helmet());
    this.server = this.express
      .get("/healthz", this.healthCheck.bind(this))
      .listen(port);
  }
}
