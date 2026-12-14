import { apiClient } from "./client";

export interface ApiHealthResponse {
  success: boolean;
  message: string;
  version: string;
}

export function getApiHealth() {
  return apiClient.get<ApiHealthResponse>("/health");
}
