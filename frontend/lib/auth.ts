import { CognitoIdentityProviderClient, SignUpCommand, InitiateAuthCommand, GetUserCommand, AdminUpdateUserAttributesCommand } from '@aws-sdk/client-cognito-identity-provider';

const client = new CognitoIdentityProviderClient({ region: process.env.NEXT_PUBLIC_AWS_REGION });

export const cognitoClient = client;

export async function signUp(email: string, password: string, name: string) {
  const command = new SignUpCommand({
    ClientId: process.env.NEXT_PUBLIC_COGNITO_CLIENT_ID!,
    Username: email,
    Password: password,
    UserAttributes: [{ Name: 'email', Value: email }, { Name: 'name', Value: name }],
  });
  return client.send(command);
}

export async function signIn(email: string, password: string) {
  const command = new InitiateAuthCommand({
    ClientId: process.env.NEXT_PUBLIC_COGNITO_CLIENT_ID!,
    AuthFlow: 'USER_PASSWORD_AUTH',
    AuthParameters: { USERNAME: email, PASSWORD: password },
  });
  return client.send(command);
}

export async function getUser(token: string) {
  const command = new GetUserCommand({ AccessToken: token });
  return client.send(command);
}
