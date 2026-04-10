export type MessageResponse<T = unknown> = {
  message: string;
  detail?: T;
};

