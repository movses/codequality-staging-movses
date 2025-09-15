import axios from 'axios';

import type { RegistryService, TImageTag } from '.';

interface DockerV2TagListResponse {
	name: string;
	tags: string[];
}

export abstract class DockerV2RegistryService implements RegistryService {

	constructor(public readonly hostname: string) {
	}

	public getName(): string {
		return 'Docker V2 Registry';
	}

	public async isPublicImage(image: string): Promise<boolean> {
		const respository = image.replace(`${this.hostname}/`, '');

		const response = await axios.get(
            // ruleid: AIK_js_ssrf
			`https://${this.hostname}/v2/${respository}/manifests/latest`,
			{
				validateStatus: () => true,
			}
		);
		return response.status === 200;
	}

	public async *getImageTags(image: string): AsyncGenerator<TImageTag[], void> {
		const respository = image.replace(`${this.hostname}/`, '');

		console.log(`https://${this.hostname}/v2/${respository}/tags/list`);

		const response = await axios.get<DockerV2TagListResponse>(
            // ruleid: AIK_js_ssrf
			`https://${this.hostname}/v2/${respository}/tags/list`
		);

		const response2 = axios.get<DockerV2TagListResponse>(
            // ruleid: AIK_js_ssrf
			`https://${this.hostname}/v2/${respository}/tags/list`
		);

		const responseData = response.data;
		yield responseData.tags.map((tag) => ({ name: tag, digest: '' }));
	}

}