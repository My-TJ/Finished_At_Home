export class HttpError extends Error {
    constructor(status, message){
        super(message);
        this.status = status;
    }
}

export function errorHandler(err, req, res, next){
    if (err.code===11000) {
        return res.status(489).json({error: {message: "This already exists."}});
    }
    const status = err.status ?? 500;
    if (status === 500) console.error(err);
    const message = status === 500 ? 'Server error.' : err.message;
    res.status(status).json({error: {message}});
}